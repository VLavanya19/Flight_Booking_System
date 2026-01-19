from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth .decorators import login_required


# Create your views here.
def register(request):
    if request.method=='POST':
        first_name_data=request.POST['first_name']
        last_name_data=request.POST['last_name']
        email_data=request.POST['email']
        username_data=request.POST['username']
        password_data=request.POST['password']
        
        try:
            existing_data=User.objects.get(username=username_data)
            return render(request,'register.html',{'username_taken':True})

        except:
            a=User.objects.create(
                first_name=first_name_data,
                last_name=last_name_data,
                email=email_data,
                username=username_data,
            
            )
            a.set_password(password_data)
            a.save()
            return redirect('login_')
    return render(request,'register.html')



def login_(request):
    if request.method=='POST':
        username_data=request.POST['username']
        password_data=request.POST['password']
        b=authenticate(username=username_data,password=password_data)
        print(b)
        if b:
            login(request,b)
            return redirect('home')

    return render(request,'login_.html')

@login_required(login_url='login_')
def logout_(request):
    logout(request)
    return redirect('login_')

def profile(request):
             return render(request,'profile.html')
    
def update_password(request):
    if request.method =='POST':
        try:
            password=User.objects.get(username=request.user.username)
            old_password_data=request.POST['oldpassword']
            old_password_verified=authenticate(username=password.username,password=old_password_data)
            if old_password_verified:
                    return render(request,'update_password.html',{'oldpassword_match':True})
               
            else:
                  return render(request,'update_password.html',{'oldpasswordonotmatch':True})
            
        except:

            new_pass_data=request.POST['newpassword']
            password.set_password(new_pass_data)
            password.save()

            return redirect('login_')

    return render (request,'update_password.html')