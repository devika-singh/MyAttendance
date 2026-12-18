from django.urls import path
from . import views
from django.contrib.auth import views as auth_view

urlpatterns = [
	path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('login/', auth_view.LoginView.as_view(extra_context={'isLogInActive':'text-white'},template_name='users/login.html'), name="login"),
    path('logout/', auth_view.LogoutView.as_view(template_name='users/logout.html'), name="logout"),
    path('records/', views.records, name='records'),
    path('records/<str:cid>', views.details, name='details'),
    path('input-form', views.input, name='input form'),
    path('delete', views.deleteData, name='delete all data'),
    path('demo/', views.start_demo, name='start_demo'),
    path('demo/reset/', views.reset_demo, name='reset_demo'),
]
