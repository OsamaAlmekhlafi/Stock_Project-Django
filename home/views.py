from django.shortcuts import render, redirect
from django.views.generic import View, TemplateView

# Create your views here.
def home(request):
     if not request.user.is_authenticated:
        return redirect('login')
     return render(request, 'home.html',{})

class AboutView(TemplateView):
    template_name = "about.html"