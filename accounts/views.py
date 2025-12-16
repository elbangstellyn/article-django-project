from django.shortcuts import render

# Create your views here.
from django.urls import reverse_lazy
from django.views import generic
from django.contrib.auth.forms import UserCreationForm


class RegisterView(generic.CreateView):
    success_url = reverse_lazy('login')
    template_name = 'register.html'
    form_class = UserCreationForm