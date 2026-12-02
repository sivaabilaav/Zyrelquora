from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        validators=[validate_password]
    )
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            "first_name",
            "email",
            "password",
            "confirm_password",
        ]

    def validate_email(self, value):
        email = value.strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise serializers.ValidationError(
                "This email address is already registered."
            )

        if User.objects.filter(username__iexact=email).exists():
            raise serializers.ValidationError(
                "This email address is already used by another account."
            )

        return email

    def validate(self, attrs):
        if attrs["password"] != attrs["confirm_password"]:
            raise serializers.ValidationError({
                "confirm_password": "Passwords do not match."
            })

        return attrs

    def create(self, validated_data):
        validated_data.pop("confirm_password")

        email = validated_data["email"]

        user = User.objects.create_user(
            username=email,
            email=email,
            first_name=validated_data["first_name"],
            password=validated_data["password"],
        )

        return user


class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ["id", "first_name", "email"]
        read_only_fields = ["id"]

    def validate_email(self, value):
        email = value.strip().lower()
        user = self.instance

        if User.objects.exclude(pk=user.pk).filter(
            email__iexact=email
        ).exists():
            raise serializers.ValidationError(
                "This email address is already registered."
            )

        if User.objects.exclude(pk=user.pk).filter(
            username__iexact=email
        ).exists():
            raise serializers.ValidationError(
                "This email address is already used by another account."
            )

        return email

    def update(self, instance, validated_data):
        email = validated_data.get("email", instance.email)

        instance.first_name = validated_data.get(
            "first_name",
            instance.first_name
        )

        instance.email = email
        instance.username = email

        instance.save()

        return instance