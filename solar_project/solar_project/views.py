from django.contrib.auth import authenticate, login, get_user_model
from django.http import HttpResponse
from django.shortcuts import render, redirect
from .forms import ContactForm, LoginForm, RegisterForm


def home_page(request):

    return render(request, "index.html", {})







def login_page(request):

    form = LoginForm(request.POST or None)
    context = {
        "form": form
    }
    
    if form.is_valid():
        print(form.cleaned_data)
        username = form.cleaned_data.get("username")
        password = form.cleaned_data.get("password")
        user = authenticate(request, username = username, password = password)
        if user is not None:
            login(request, user)
            #context["form"] = LoginForm()
            return redirect("/")
        else:
            print("Error")


    return render(request, "auth/login.html", context)



User = get_user_model()
def register_page(request):
    form = RegisterForm(request.POST or None)
    
    if form.is_valid():
        print(form.cleaned_data)
        username = form.cleaned_data.get("username")
        email    = form.cleaned_data.get("email")
        password = form.cleaned_data.get("password")
        new_user = User.objects.create_user(username, email, password)

    return render(request, "", {})





def about_page(request):

    return render(request, "index.html", {})


def contact_page(request):

    return render(request, "index.html", {})


def news_page(request):

    return render(request, "index.html", {})



def accounting_page(request):

    return render(request, "index.html", {})


def financial_page(request):

    return render(request, "index.html", {})


def analytics_page(request):

    return render(request, "index.html", {})


def audit_page(request):

    return render(request, "index.html", {})