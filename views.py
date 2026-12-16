from django.shortcuts import render

from django.http import HttpResponse
# Create your views here.

def home( request ):
    return HttpResponse ( "hiii bro home page")

def dy(request, x):
    return HttpResponse (f" hellow bother {x} ")

def box( request ):
    return HttpResponse ( " hellow , This is a Box Home View .")


def box1( request ):
    return HttpResponse ( " hellow , This is a Box1 Home View 1. ")

def box2( request ):
    return HttpResponse ( " hellow , This is a Box2 Home View 2. ")

def box3( request ):
    return HttpResponse ( " hellow , This is a Box3 Home View 3. ")