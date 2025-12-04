from django.urls import path
from . import views

urlpatterns=[
    path('home',views.home,name='home'),
    path('',views.login_,name='login_'),
    path('register_',views.register_,name='register_'),
    path('logout_',views.logout_,name='logout_'),
    path('profile',views.profile,name='profile')
]