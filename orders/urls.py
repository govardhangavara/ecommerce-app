from django.urls import path

from .views import (
    checkout,
    payment,
    success,
    my_orders

)

urlpatterns = [

    path(
        '',
        checkout
    ),

    path(
        'payment/',
        payment
    ),

    path(
        'success/',
        success,
        name='success'
    ),
    path(
    'my-orders/',
    my_orders,
    name='my_orders'
),
]