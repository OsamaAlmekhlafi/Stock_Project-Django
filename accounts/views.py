from django.shortcuts import render,redirect
from .forms import *
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from .models import *
from django.utils.translation import gettext as _ 

# Create your views here.
def register(request):
  form = RegisterForm()
  if request.user.is_authenticated:
    messages.warning(request, _("You are already logged in."))
    return redirect('home')
  if request.POST:
    form =RegisterForm(request.POST)
    if form.is_valid():
      new_user = form.save()
      username=form.cleaned_data['username']
      password = form.cleaned_data['password1']

      new_user = authenticate(request,username=username,password=password)
      login(request,new_user)

      messages.success(request, _("Make user successfully.."))
      return redirect('home')
  
  return render(request,'register.html',{'form':form})



def user_login(request):
  get_next = request.GET.get('next')
  if request.user.is_authenticated:
    messages.warning(request,f'You are already logged in, welcome {request.user}')
    return redirect('home')
  if request.POST:
    
    form = LoginForm(request.POST)
    if form.is_valid():
      username = form.cleaned_data['username']
      password = form.cleaned_data['password']
      user = authenticate(request,username=username,password=password)
      if user:
        login(request,user)
        messages.info(request, _("Login Successfully! Welcome to our website {request.user.username}, This Message From Developer [Osama Alhadad]"))
        return redirect('home')
  else:
    form = LoginForm()
  
  return render(request,'login.html',{'form':form,'next':get_next})



def user_logout(request):
  logout(request)
  messages.warning(request, _('LoggedOut Successfully...'))
  return redirect('login')



def change_password(request):
  if not request.user.is_authenticated:
    return redirect('login')
  if request.POST:
    form = ChangePassForm(request.user,request.POST)
    if form.is_valid():
      user = form.save()
      login(request,user)
      messages.success(request, _("Password Changed Successfully"))
      return redirect('home')
  else:
    form = ChangePassForm(request.user)

  return render(request,'change-pass.html',{'form':form})



def user_profile(request,pk):
  profile = Profile.objects.get(id=pk)
  if request.POST:
    form = ProfileForm(request.POST,request.FILES,instance=profile)
    if form.errors:
      messages.warning(request,f'{form.errors}')
    if form.is_valid():
      new = form.save(commit=False)
      new.user = request.user
      new.save()
      messages.success(request, _('Profile Updated  Successfully..!'))
      return redirect('profile', profile.id)
  else:
    form = ProfileForm(instance=profile)
  return render(request,'profile.html',{'form':form,'profile':profile})



# # greetings/views.py

# from django.http import JsonResponse
# from django.views import View

# class GreetingView(View):
#     def get(self, request):
#         # Get the 'name' query parameter, defaulting to 'Guest' if not provided
#         name = request.GET.get('name', 'Guest')
        
#         # Create the response message
#         message = f"Hello, {name}!"
        
#         # Return the JSON response
#         return JsonResponse({"message": message})
    
# # greetings/urls.py

# from django.urls import path
# from .views import GreetingView

# urlpatterns = [
#     path('api/greeting', GreetingView.as_view(), name='greeting'),
# ]


# # myproject/settings.py

# # INSTALLED_APPS = [
# #     ...
# #     'greetings',
# # ]

# # myproject/urls.py

# # from django.contrib import admin
# # from django.urls import path, include

# # urlpatterns = [
# #     path('admin/', admin.site.urls),
# #     path('', include('greetings.urls')),  # Include greetings app URLs
# # ]


# # GET http://127.0.0.1:8000/api/greeting?name=yourname

# # json
# {
#     "message": "Hello, yourname!"

# }

# # response 
# # # {
# #     "message": "Hello, Guest!"
# # }