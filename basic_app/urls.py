from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login', views.login_page, name='login_page'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('select-profession/', views.select_profession, name='select_profession'),
    path('file-provider/', views.file_provider_page, name='file_provider'),
    path("nearby-providers/", views.nearby_providers, name="nearby_providers"),
    path('feedback/', views.feedback_view, name='feedback'),
    path('servicess/', views.servicess, name='servicess'),



]
