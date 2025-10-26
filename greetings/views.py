from django.shortcuts import render

# Create your views here.


from django.http import JsonResponse
from django.views import View

class GreetingView(View):
    def get(self, request):

        name = request.GET.get('name', 'Guest')
        
        message = f"Hello, {name}!"
        
        return JsonResponse({"message": message})
    
    # json
    {
        "message": "Hello, Osama_Mudhish!"

    }
    
# greetings/urls.py


# myproject/settings.py

# INSTALLED_APPS = [
#     ...
#     'greetings',
# ]


# myproject/urls.py


# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', include('greetings.urls')),  # Include greetings app URLs
# ]

# استخدم هذا في ال URL في المتصفح
# http://127.0.0.1:8000/greeting?name=Osama_Mudhish

# # json
# {
#     "message": "Hello, Osama_Mudhish!"

# }
