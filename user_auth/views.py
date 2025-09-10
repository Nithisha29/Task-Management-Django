from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from user_auth.forms import CustomUserCreationForm
from django.contrib.auth.decorators import login_required
from valinix import validate_password,ValidationError
from django.contrib.auth import authenticate,login,logout

# Create your views here.
def user_signup(request):
    if request.method == 'POST':
        signup_form = CustomUserCreationForm(request.POST)
        if signup_form.is_valid():
            signup_form.save()
            messages.success(request,'Signup succesfully!')
            return redirect('login')
        else:
            
            messages.error(request,'correct the below error')
    else:
        signup_form = CustomUserCreationForm()
    return render(request,'signup.html',{'signup_form':signup_form})   

                  


def user_login(request):
    if request.method == 'POST':
       login_form = AuthenticationForm(request, data=request.POST)
       if login_form.is_valid():
            user=login_form.get_user()
            login(request,user)
            return redirect('home')
       else:
            messages.error(request,'correct the below error')
    else:
        login_form = AuthenticationForm()
    return render(request,'login.html',{'login_form':login_form})   



def user_logout(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def home1(request):
    return render(request,'home1.html')




# from django.shortcuts import render,redirect
# from django.contrib import messages
# from django.contrib.auth.models import User
# from valinix import validate_password, ValidationError
# from django.contrib.auth import authenticate,login,logout
# from django.contrib.auth.forms import AuthenticationForm
# from user_auth.forms import CustomUserCreationForm
# # from django.contrib.auth.decorators import login_required    


# def  user_signup(request):
#     if request.method=='POST':
#         signup_form=CustomUserCreationForm(request.POST)
#         if signup_form.is_valid():
#             signup_form.save()
#             messages.success(request,'SignUp Successfully')
#             return redirect('login')
#         else:
#             messages.error(request,'Password Does not match')
#     else:
#             signup_form=CustomUserCreationForm()
#     return render(request, 'signup.html', {'signup_form': signup_form}) 


# def  user_login(request):
#     if request.method=='POST':
#         login_form=AuthenticationForm(request,data=request.POST)
#         if login_form.is_valid():
#             user=login_form.get_user()
#             login(request,user)
#             return redirect('home')
#         else:
#             messages.error(request,'Login is not Successful!!!')
#     else:
#              login_form=AuthenticationForm()
#     return render(request, 'login.html', {'login_form': login_form})      

# def user_logout(request):
#     logout(request)
#     return redirect('login')


# def home(request):
#     return render(request,'home.html')