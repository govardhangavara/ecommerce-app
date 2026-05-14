from django.shortcuts import render

from .models import (Product,
                     Category
                     )


def product_list(request):
    
    search = request.GET.get(
        'search'
    )

    category_id = request.GET.get(
        'category'
    )

    products = Product.objects.all()

    if search:

        products = products.filter(
            title__icontains=search
        )

    if category_id:

        products = products.filter(
            category_id=category_id
        )

    categories = Category.objects.all()

    return render(
        request,
        'products/product_list.html',
        {
            'products': products,
            'categories': categories
        }
    )