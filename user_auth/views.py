from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required(login_url='login_')
def home(request):
    return render(request, 'home.html')

def login_(request):

    if request.method =='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(username=username,email=username,password=password)
        print(request,user)
        if user:
            login(request,user)
            return redirect('home')
        else: 
            return render (request,'login_.html',{'status':True})

    return render(request,'login_.html')

def register_(request):

    if request.method=='POST':
        first_name=request.POST['firstname']
        last_name=request.POST['lastname']
        email=request.POST['email']
        username=request.POST['username']
        password=request.POST['password']
        confirm_password=request.POST['confirmpassword']
        print(first_name,last_name,email,username,password,confirm_password)

        if password != confirm_password:
            return render(request,'register_.html',{'notmatch':True})
        
        elif (
            len(password)<8 or
            not any(i.isupper() for i in password)or
            not any(i.isdigit() for i in password)or
            not any(i in "!@#$%^&*_-<>?;:'{}\|()/*-+=" for i in password)
        ):
            return render(request,'register_.html',{'weak':True})

        try:
            u=User.objects.get(username=username)
            return render(request,'register_.html',{'status':True})
        except:
            u=User.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                username=username
            )
            u.set_password(password)
            u.save()
            return  redirect('home')
    
    return render(request, 'register_.html')

def logout_(request):
    logout(request)
    return redirect('home')

def profile(request):
    return render(request,'profile.html')