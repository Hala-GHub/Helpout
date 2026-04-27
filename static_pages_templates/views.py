from django.shortcuts import render

def home(request):
    return render(request, 'static_pages_templates/home.html')

def services(request):
    return render(request, 'static_pages_templates/services.html')

def contact(request):
    return render(request, 'static_pages_templates/contact.html')

def about(request):
    return render(request, 'static_pages_templates/about.html')