from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ProductSerializer
from .models import Product, Category


def product_list(request):

    search = request.GET.get("search")

    category_id = request.GET.get("category")

    products = Product.objects.all()

    if search:

        products = products.filter(title__icontains=search)

    if category_id:

        products = products.filter(category_id=category_id)

    categories = Category.objects.all()

    return render(
        request,
        "products/product_list.html",
        {"products": products, "categories": categories},
    )


@api_view(['GET'])
def product_api(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)

@api_view(["GET"])
def product_detail_api(request, id):

    product = Product.objects.get(id=id)

    serializer = ProductSerializer(product)

    return Response(serializer.data)

@api_view(["POST"])
def create_product_api(request):

    serializer = ProductSerializer(
        data=request.data
    )

    if serializer.is_valid():

        serializer.save()

        return Response(
            serializer.data,
            status=201
        )

    return Response(
        serializer.errors,
        status=400
    )