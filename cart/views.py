from django.shortcuts import render, redirect, get_object_or_404

from django.http import HttpResponse

from .models import Cart, CartItem

from products.models import Product


def add_to_cart(request, product_id):

    if not request.user.is_authenticated:

        return HttpResponse("LOGIN REQUIRED")

    product = get_object_or_404(Product, id=product_id)
 
    if product.stock == 0:
        return HttpResponse("Sorry, this product is out of stock.")

    cart, created = Cart.objects.get_or_create(user=request.user)

    cart_item = CartItem.objects.filter(cart=cart, product=product).first()

    if cart_item:
    
        if cart_item.quantity >= product.stock:
            return HttpResponse("Maximum available stock reached.")

        cart_item.quantity += 1
        cart_item.save()

    else:

        CartItem.objects.create(cart=cart, product=product, quantity=1)

    return redirect("/")


def cart_detail(request):
    
    cart = Cart.objects.filter(user=request.user).first()

    cart_items = []

    total_amount = 0

    if cart:

        cart_items = CartItem.objects.filter(cart=cart)

        for item in cart_items:

            item.subtotal = item.product.price * item.quantity

            total_amount += item.subtotal

    return render(
        request,
        "cart/cart_detail.html",
        {
            "cart_items": cart_items,
            "total_amount": total_amount,
        },
    )


def increase_quantity(request, item_id):
    
    cart_item = CartItem.objects.get(id=item_id)

    if cart_item.quantity < cart_item.product.stock:
        cart_item.quantity += 1
        cart_item.save()

    return redirect("/cart/")


def decrease_quantity(request, item_id):

    cart_item = CartItem.objects.get(id=item_id)

    if cart_item.quantity > 1:

        cart_item.quantity -= 1

        cart_item.save()

    else:

        cart_item.delete()

    return redirect("/cart/")


def remove_item(request, item_id):

    cart_item = CartItem.objects.get(id=item_id)

    cart_item.delete()

    return redirect("/cart/")
