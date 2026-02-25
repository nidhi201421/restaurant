from django.urls import path
from .views import home_view,dashboard_home,dashboard_about,dashboard_menu,menu_create,create_about,create_home,edit_menu,delete_menu,edit_about,delete_about,edit_home,delete_home,logout_view,profile_view,login_view,signup_view,home_detail,about_detail,menu_detail,toggle_home_status

urlpatterns = [
    path('', home_view, name='home'),
    path('dash/home/',dashboard_home,name='dash_home'),
    path('home/toggle/<int:id>/', toggle_home_status, name='toggle_home_status'),
    path('home/create/',create_home, name='create_home'),
    path('home/detail/<int:id>/',home_detail,name='home_detail'),
    path('home/edit/<int:id>/',edit_home, name='edit_home'),
    path('home/delete/<int:id>/',delete_home, name='delete_home'),
    path('dash/about/',dashboard_about,name='dash_about'),
    path('about/create/',create_about, name='create_about'),
    path('about/detail/<int:id>/',about_detail,name='about_detail'),
    path('about/edit/<int:id>/',edit_about, name='edit_about'),
    path('about/delete/<int:id>/',delete_about, name='delete_about'),
    path('dash/menu/',dashboard_menu,name='dash_menu'),
    path('menu/create/',menu_create, name='menu_create'),
    path('menu/detail/<int:id>/',menu_detail,name='menu_detail'),
    path('menu/edit/<int:id>/',edit_menu, name='edit_menu'),
    path('menu/delete/<int:id>/',delete_menu, name='delete_menu'),
    path('signup/',signup_view,name='signup'),
    path('login/',login_view,name='login'),
    path('logout/',logout_view,name='logout'),
    path('profile/',profile_view,name='profile')
]
