from django.contrib import messages
from django.shortcuts import render, redirect

from accounts.forms import CustomUserCreationForm


# Create your views here.
def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully')
        else:
            messages.error(request, 'Error creating account')
    else:
        form = CustomUserCreationForm()
    return render(request, 'templates/signup.html', {'form': form})