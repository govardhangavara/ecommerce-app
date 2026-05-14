from django.shortcuts import (
    render,
    redirect
)

from .models import (
    Order,
    OrderItem
)

from cart.models import (
    Cart,
    CartItem
)


def checkout(request):

    return render(
        request,
        'orders/checkout.html'
    )


def payment(request):
    
    if request.method == 'POST':

        full_name = request.POST.get(
            'full_name'
        )

        phone = request.POST.get(
            'phone'
        )

        address = request.POST.get(
            'address'
        )

        payment_method = request.POST.get(
            'payment_method'
        )

        order = Order.objects.create(

            user=request.user,

            full_name=full_name,

            phone=phone,

            address=address,

            payment_method=payment_method
        )

        cart = Cart.objects.get(
            user=request.user
        )

        cart_items = CartItem.objects.filter(
            cart=cart
        )
        
        for item in cart_items:
    
            if item.quantity > item.product.stock:

                return render(
            request,
            'orders/payment.html',
            {
                'error': f'{item.product.title} is out of stock'
            }
        )

        for item in cart_items:

            OrderItem.objects.create(

                order=order,

                product=item.product,

                quantity=item.quantity
            )
        item.product.stock -= item.quantity

        item.product.save()    

        cart_items.delete()

        return redirect(
            'success'
        )

    return render(
        request,
        'orders/payment.html'
    )


def success(request):

    return render(
        request,
        'orders/success.html'
    )
    
def my_orders(request):
    
    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'orders/my_orders.html',
        {
            'orders': orders
        }
    )    