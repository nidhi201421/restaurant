from django.shortcuts import render,redirect,get_object_or_404
from .models import Home, About, Menu, Contact, Customuser
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here

def home_view(request):
    home = Home.objects.filter(is_active=True).first()
    about = About.objects.filter(is_active=True).first()

    starters = Menu.objects.filter(category='starters')
    breakfast = Menu.objects.filter(category='breakfast')
    lunch = Menu.objects.filter(category='lunch')
    dinner = Menu.objects.filter(category='dinner')
    if request.method == "POST":
      name = request.POST.get('name')
      email = request.POST.get('email')
      phone = request.POST.get('phone')
      message_text = request.POST.get('message')

      Contact.objects.create(
        name=name,
        email=email,
        phone=phone,
        message=message_text
      )

      send_mail(
        subject=f"New Contact Message from {name}",
        message=f"Name: {name}\nEmail: {email}\nPhone: {phone}\n\nMessage:\n{message_text}",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=['nidhisingh111e@gmail.com'], 
      )

      messages.success(request, "Thank you! Your message has been sent successfully.")
      return redirect('home')

    context = {
        'home': home,
        'about': about,
        'starters': starters,
        'breakfast': breakfast,
        'lunch': lunch,
        'dinner': dinner,
    }

    return render(request, 'frontend/home.html', context)

@login_required
def dashboard_home(request):
    items = Home.objects.all()
    return render(request, "backend/pages/home.html", {'items': items})


def toggle_home_status(request, id):
    home = get_object_or_404(Home, id=id)

    home.is_active = not home.is_active
    home.save()

    return redirect('dash_home') 


# create home

def create_home(request):
    if request.method == "POST":
        title = request.POST.get('title')
        descriptions = request.POST.get('descriptions')
        home_image = request.FILES.get('home_image')
        Home.objects.create(
            title=title,
            descriptions=descriptions,
            home_image=home_image,
            is_active=True
        )
        return redirect('dash_home')
    return render(request, 'backend/pages/create_home.html')

# home detail

def home_detail(request, id):
    item = get_object_or_404(Home, id=id)
    return render(request, 'backend/pages/home_detail.html', {'item': item})

# edit home

def edit_home(request, id):
    home = get_object_or_404(Home, id=id)
    if request.method == "POST":
        home.title = request.POST.get('title')
        home.descriptions = request.POST.get('descriptions')
        home.is_active = True if request.POST.get('is_active') == 'on' else False

        if request.FILES.get('home_image'):
            home.home_image = request.FILES.get('home_image')

        home.save()
        return redirect('dash_home')

    return render(request, 'backend/pages/home_edit.html', {'home': home})

# delete home

def delete_home(request, id):
    home = get_object_or_404(Home, id=id)
    home.delete()
    return redirect('dash_home')


def dashboard_about(request):
    about = About.objects.all()
    return render(request, "backend/pages/about.html", {'about': about})

# create about

def create_about(request):
    if request.method == "POST":
        welcome_word = request.POST.get('welcome_word')
        list1 = request.POST.get('list1')
        list2 = request.POST.get('list2')
        list3 = request.POST.get('list3')
        about_description = request.POST.get('about_description')
        about_image = request.FILES.get('about_image')
        About.objects.create(
            welcome_word=welcome_word,
            list1=list1,
            list2=list2,
            list3=list3,
            about_description=about_description,
            about_image=about_image,
            is_active=True
        )
        return redirect('dash_about')
    return render(request, 'backend/pages/create_about.html')

# about detail
def about_detail(request, id):
    about = get_object_or_404(About, id=id)
    return render(request, 'backend/pages/about_detail.html', {'about': about})

# edit about

def edit_about(request, id):
    about = get_object_or_404(About, id=id)
    if request.method == "POST":
        about.welcome_word = request.POST.get('welcome_word')
        about.list1 = request.POST.get('list1')
        about.list2 = request.POST.get('list2')
        about.list3 = request.POST.get('list3')
        about.about_description = request.POST.get('about_description')
        about.is_active = True if request.POST.get('is_active') == 'on' else False

        if request.FILES.get('about_image'):
            about.about_image = request.FILES.get('about_image')

        about.save()
        return redirect('dash_about')

    return render(request, 'backend/pages/about_edit.html', {'about': about})

# delete menu

def delete_about(request, id):
    about = get_object_or_404(About, id=id)
    about.delete()
    return redirect('dash_about')


def dashboard_menu(request):
    menu = Menu.objects.all()
    return render(request, "backend/pages/menu.html",  {'menu': menu})

# create menu

def menu_create(request):
    if request.method == 'POST':
        category = request.POST.get('category')
        title = request.POST.get('title')
        description = request.POST.get('description')
        price = request.POST.get('price')
        image = request.FILES.get('image')  
        Menu.objects.create(
            category=category,
            title=title,
            description=description,
            price=price,
            image=image
        )
        return redirect('dash_menu')  
    return render(request, 'backend/pages/create_menu.html')

# menu detail
def menu_detail(request, id):
    menu = get_object_or_404(Menu, id=id)
    return render(request, 'backend/pages/menu_detail.html', {'menu': menu})

# edit menu

def edit_menu(request, id):
    menu = get_object_or_404(Menu, id=id)
    if request.method == "POST":
        menu.category = request.POST.get('category')
        menu.title = request.POST.get('title')
        menu.description = request.POST.get('description')
        menu.price = request.POST.get('price')

        if request.FILES.get('image'):
            menu.image = request.FILES.get('image')

        menu.save()
        return redirect('dash_menu')

    return render(request, 'backend/pages/menu_edit.html', {'menu': menu})

# delete menu

def delete_menu(request, id):
    menu = get_object_or_404(Menu, id=id)
    menu.delete()
    return redirect('dash_menu')

from django.contrib.auth import authenticate, login, logout

from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm


def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            messages.error(request, "Passwords do not match")
        elif Customuser.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
        else:
            user = Customuser.objects.create_user(username=username, password=password)
            user.save()
            messages.success(request, "Account created successfully!")
            return redirect('login')  # redirect to login page

    return render(request, 'backend/pages/signup.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dash_home')
        else:
            messages.error(request, "Invalid username or password")
    return render(request, "backend/pages/login.html")


@login_required
def profile_view(request):
    return render(request,'backend/pages/profile.html')

 
@login_required
def logout_view(request):
    logout(request)
    return redirect('login')






