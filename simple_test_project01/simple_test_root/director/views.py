from operator import mod
from pyexpat import model
from re import template
from typing import List
from django.shortcuts import render
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.core.mail import send_mail, get_connection
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from . models import SpinOff
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404


from django.http import HttpResponseRedirect
from django.core.mail import send_mail, get_connection

def index(request):
    return render(request, 'director/index.html')


class SpinOffList(ListView):
    model = SpinOff
    template_name = 'director/spinnoff.html'
    context_object_name = 'SpinOffList'

class AddSpinOff(CreateView):
    model = SpinOff
    template_name = 'director/create_spinoff.html'
    fields = ["char", "explanation", "name"]




