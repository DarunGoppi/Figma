from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect
from .forms import RegistrationForm


def home(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('success')

    else:
        form = RegistrationForm()

    return render(request, 'registration.html', {
        'form': form
    })


def success(request):
    return render(request, 'success.html')
