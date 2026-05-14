from django.shortcuts import (
    render,
    redirect
)

from django.http import HttpResponse


from django.contrib.auth.models import User

from django.contrib.auth import (
    authenticate,
    login,
    logout
)


def register_view(request):

    if request.method == 'POST':

        username = request.POST.get(
            'username'
        )

        password = request.POST.get(
            'password'
        )

        confirm_password = request.POST.get(
            'confirm_password'
        )

        if password != confirm_password:

            return HttpResponse(
                "Passwords Do Not Match"
            )

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect('/login/')

    return render(
        request,
        'accounts/register.html'
    )


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get(
            'username'
        )

        password = request.POST.get(
            'password'
        )

        user = authenticate(
            username=username,
            password=password
        )

        if user:

            login(request, user)

            return redirect('/')

        else:

            return HttpResponse(
                "Invalid Username Or Password"
            )

    return render(
        request,
        'accounts/login.html'
    )


def logout_view(request):

    logout(request)

    return redirect('/login/')

from .models import UserProfile




def profile_view(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        profile.phone = request.POST.get(
            'phone'
        )

        profile.address = request.POST.get(
            'address'
        )

        profile.city = request.POST.get(
            'city'
        )

        profile.pincode = request.POST.get(
            'pincode'
        )

        profile.save()

    return render(
        request,
        'accounts/profile.html',
        {
            'profile': profile
        }
    )