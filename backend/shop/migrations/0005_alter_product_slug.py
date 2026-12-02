
from django.db import migrations, models
from django.utils.text import slugify


def populate_product_slugs(apps, schema_editor):
    Product = apps.get_model('shop', 'Product')
    db_alias = schema_editor.connection.alias

    products = Product.objects.using(db_alias).order_by('id')

    used_slugs = set(
        products.exclude(slug__isnull=True)
        .exclude(slug='')
        .values_list('slug', flat=True)
    )

    for product in products.filter(
        models.Q(slug__isnull=True) | models.Q(slug='')
    ).iterator():

        base_slug = slugify(product.name) or f"product-{product.pk}"
        new_slug = base_slug
        counter = 2

        while new_slug in used_slugs:
            new_slug = f"{base_slug}-{counter}"
            counter += 1

        Product.objects.using(db_alias).filter(
            pk=product.pk
        ).update(slug=new_slug)

        used_slugs.add(new_slug)


class Migration(migrations.Migration):

    dependencies = [
        ('shop', '0004_review'),
    ]

    operations = [
        migrations.RunPython(
            populate_product_slugs,
            migrations.RunPython.noop,
        ),
        migrations.AlterField(
            model_name='product',
            name='slug',
            field=models.SlugField(
                blank=True,
                null=True,
                unique=True
            ),
        ),
    ]
