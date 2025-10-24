from django.shortcuts import render

# Create your views here.
from django.http import HttpResponseRedirect

def site(request, dominio):
    return HttpResponseRedirect(f"https://{dominio}")