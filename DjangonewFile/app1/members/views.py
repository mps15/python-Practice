from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

from django.template import loader  # from tamplate file

def members(request):

    template = loader.get_template('first.html')

    return HttpResponse(template.render())
    # return HttpResponse("Hello , welcome to Django Session!!!...")   























































