// Zyrelquora - Shopping Insights Dashboard

document.addEventListener('DOMContentLoaded', function () {

    // Read actual database data from Django
    const categoryLabels = JSON.parse(
        document.getElementById('category-labels').textContent
    );

    const categoryValues = JSON.parse(
        document.getElementById('category-values').textContent
    );

    const productLabels = JSON.parse(
        document.getElementById('product-labels').textContent
    );

    const productPrices = JSON.parse(
        document.getElementById('product-prices').textContent
    );

    const stockLabels = JSON.parse(
        document.getElementById('stock-labels').textContent
    );

    const stockValues = JSON.parse(
        document.getElementById('stock-values').textContent
    );


    // Common Chart Settings
    Chart.defaults.font.family = 'Poppins, Inter, Arial, sans-serif';
    Chart.defaults.color = '#575755';


    // 1. Category Distribution
    const categoryCtx = document.getElementById('categoryChart').getContext('2d');
    new Chart(categoryCtx, {
        type: 'doughnut',

        data: {
            labels: categoryLabels,
            datasets: [{
                data: categoryValues,
                backgroundColor: [
                    '#1E3A8A',
                    '#2563EB',
                    '#0F766E',
                    '#D97706',
                    '#D92B2B',
                    '#334155'
                ],
                hoverBackgroundColor: [
                    '#172C69',
                    '#1D4ED8',
                    '#115E59',
                    '#B45309',
                    '#B82020',
                    '#1E293B'
                ],
                borderWidth: 3,
                borderColor: '#FFFFFF',
                hoverOffset: 10
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '66%',
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        usePointStyle: true,
                        pointStyle: 'circle',
                        padding: 18,
                        font: {
                            size: 12,
                            weight: '600'
                        }
                    }
                },
                tooltip: {
                    backgroundColor: '#121212',
                    titleColor: '#FFFFFF',
                    bodyColor: '#F4F4F2',
                    padding: 12,
                    cornerRadius: 8
                }
            }
        }
    });


    // 2. Stock Overview
    const stockCtx = document.getElementById('stockChart').getContext('2d');
    new Chart(stockCtx, {
        type: 'doughnut',

        data: {
            labels: stockLabels,
            datasets: [{
                data: stockValues,
                backgroundColor: [
                    '#1E3A8A',
                    '#D92B2B'
                ],
                hoverBackgroundColor: [
                    '#172C69',
                    '#B82020'
                ],
                borderWidth: 3,
                borderColor: '#FFFFFF',
                hoverOffset: 10
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '66%',
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        usePointStyle: true,
                        pointStyle: 'circle',
                        padding: 18,
                        font: {
                            size: 12,
                            weight: '600'
                        }
                    }
                },
                tooltip: {
                    backgroundColor: '#121212',
                    titleColor: '#FFFFFF',
                    bodyColor: '#F4F4F2',
                    padding: 12,
                    cornerRadius: 8
                }
            }
        }
    });


    // 3. Product Price Comparison (Gradient horizontal bars)
    const priceCanvas = document.getElementById('priceChart');
    const priceCtx = priceCanvas.getContext('2d');

    const priceGradient = priceCtx.createLinearGradient(0, 0, priceCanvas.width || 900, 0);
    priceGradient.addColorStop(0, '#1E3A8A');
    priceGradient.addColorStop(0.55, '#2563EB');
    priceGradient.addColorStop(1, '#3B82F6');

    new Chart(priceCtx, {
        type: 'bar',

        data: {
            labels: productLabels,
            datasets: [{
                label: 'Product Price (₹)',
                data: productPrices,
                backgroundColor: priceGradient,
                hoverBackgroundColor: '#1E3A8A',
                borderRadius: 6,
                barPercentage: 0.72,
                categoryPercentage: 0.82
            }]
        },

        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: false,

            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    backgroundColor: '#121212',
                    titleColor: '#FFFFFF',
                    bodyColor: '#F4F4F2',
                    padding: 12,
                    cornerRadius: 8,
                    callbacks: {
                        label: function (context) {
                            return 'Price: ₹' + context.parsed.x;
                        }
                    }
                }
            },

            scales: {
                x: {
                    beginAtZero: true,
                    grid: {
                        color: '#E5E7EB'
                    },
                    border: {
                        display: false
                    },
                    ticks: {
                        color: '#575755',
                        font: {
                            size: 11,
                            weight: '500'
                        },
                        callback: function (value) {
                            return '₹' + value;
                        }
                    }
                },
                y: {
                    grid: {
                        display: false
                    },
                    border: {
                        display: false
                    },
                    ticks: {
                        color: '#121212',
                        font: {
                            size: 12,
                            weight: '600'
                        }
                    }
                }
            }
        }
    });

});