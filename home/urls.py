from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="home"),
    path('features/', views.features, name="features"),
    path('pricing/', views.pricing, name="pricing"),
    path('faqs/', views.faqs, name="faqs"),
    path('about/', views.about, name="about"),
    path('contact/', views.contact, name="contact"),
    path('policy/', views.policy, name="policy"),
    path('terms/', views.terms, name="terms"),
    path('subscribe/', views.subscribe, name='subscribe'),
    path('login/', views.login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout, name='logout'),
]
