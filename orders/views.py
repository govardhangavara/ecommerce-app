from django.shortcuts import render, redirect

from .models import Order, OrderItem
from cart.models import Cart, CartItem
from accounts.models import UserProfile


def checkout(request):

    profile, created = UserProfile.objects.get_or_create(user=request.user)
    return render(
        request,
        "orders/checkout.html",
        {
            "profile": profile,
        },
    )


def payment(request):
    profile = UserProfile.objects.get(user=request.user)
    # Get cart and cart items
    cart = Cart.objects.get(user=request.user)
    cart_items = CartItem.objects.filter(cart=cart)

    # Calculate total amount
    total_amount = 0

    for item in cart_items:
        total_amount += item.product.price * item.quantity

    if request.method == "POST":
        print("METHOD:", request.method)
        print("POST:", request.POST)
        print("FULL NAME:", request.POST.get("full_name"))
        print("PHONE:", request.POST.get("phone"))
        print("ADDRESS:", request.POST.get("address"))

        full_name = profile.full_name
        phone = profile.phone
        address = profile.address
        payment_method = request.POST.get("payment_method")

        # Check stock
        for item in cart_items:
            if item.quantity > item.product.stock:
                return render(
                    request,
                    "orders/payment.html",
                    {
                        "error": f"{item.product.title} is out of stock",
                        "total_amount": total_amount,
                    },
                )

        # Create order
        order = Order.objects.create(
            user=request.user,
            full_name=full_name,
            phone=phone,
            address=address,
            payment_method=payment_method,
            total_amount=total_amount,
        )

        # Create order items and reduce stock
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
            )

            item.product.stock -= item.quantity
            item.product.save()

        # Clear cart
        cart_items.delete()

        return redirect("success")

    # GET request
    return render(
        request,
        "orders/payment.html",
        {
            "cart_items": cart_items,
            "total_amount": total_amount,
        },
    )


def success(request):

    return render(request, "orders/success.html")


def my_orders(request):

    orders = Order.objects.filter(user=request.user).order_by("-created_at")

    return render(
        request,
        "orders/my_orders.html",
        {
            "orders": orders,
        },
    )