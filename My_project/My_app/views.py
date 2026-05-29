from django.shortcuts import render,redirect
from django.contrib.auth import login
from .models import CustomerUser
from .forms import CustomerUserForm
from django.core.mail import send_mail
import random
import string

def generate_credentials(role = 'customer'):
    if role.lower() == 'customer':
        prefix = 'C'
    elif role.lower() == 'seller':
        prefix = 'S'
    else:
        prefix = 'U'  # Default prefix for unknown roles

    username = prefix + ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
    password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return username, password

def create_user(request):
    if request.method == 'POST':
        form = CustomerUserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            username, password = generate_credentials(user.role)
            user.username = username
            user.set_password(password)
            user.save()
            send_mail(
                'Your Account Credentials',
                f'Username: {username}\nPassword: {password}',
                'yathribhamza636@gmail.com',
                [user.email],
                fail_silently=False,
            )
    else:
        form = CustomerUserForm()
    return render(request, 'create_user.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = CustomerUser.objects.get(email=email)
            if user.check_password(password):
                login(request, user)
                return redirect('home')  # Redirect to home page after successful login
            else:
                error_message = 'Invalid password'
        except CustomerUser.DoesNotExist:
            error_message = 'User with this email does not exist'
    else:
        error_message = None
    return render(request, 'login.html', {'error_message': error_message})



# Create your views here.
