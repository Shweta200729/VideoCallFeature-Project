from django.shortcuts import render, redirect
from .forms import signup
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def signup_view(request):
    if request.method == "POST":
        form = signup(request.POST)
        if form.is_valid():
            user = form.save()  # Creates and saves user in the DB
            login(request, user)  # Log the user in immediately
            return redirect("loginpage")  # Redirect to login page
        else:
            print(form.errors)  # <-- Helpful for debugging invalid form
    else:
        form = signup()
    
    return render(request, "channel/sign_up.html", {"form": form})
def loginpage(request):
    try:
        if request.method == "POST":
            form = AuthenticationForm(request, data=request.POST)
            if form.is_valid(): 
                user = form.get_user()
                login(request, user)
                return redirect("dashboard")
            else:
                messages.error(request, "Invalid username or password.")
        else:
            form = AuthenticationForm()  
        return render(request, 'channel/loginpage.html', {'form': form})  
    except Exception as e:
        print(e)
        messages.error(request, "An unexpected error occurred. Please try again.")
        form = AuthenticationForm()
        return render(request, 'channel/loginpage.html', {'form': form})
    
@login_required
def dashboardpage(request):
    return render(request, "channel/dashboardpage.html")
   
@login_required
def videocall (request):
    return render(request, "channel/videocall.html",{'name':request.user.username})

@login_required
def logout_view(request):
    logout(request)
    return redirect("loginpage")

@login_required
def joinroom_view(request):
    if request.method=="POST":
        roomID=request.POST['roomID']
        return redirect("/meeting?roomID="+roomID)
    return render (request,"channel/joinRoomId.html")











