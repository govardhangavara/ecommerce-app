from django.urls import path

from .views import (product_list, product_api, product_detail_api, create_product_api)

urlpatterns = [
    path("", product_list),
    
    path('api/products/', product_api),
    
    path('api/products/<int:id>/', product_detail_api),
    
    path('api/products/create/', create_product_api)
]
