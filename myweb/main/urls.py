from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('about.html', views.about, name='about'),
    path('faq.html', views.faq, name='faq'),
    path('resume.html', views.resume, name='resume'),
    path('gear.html', views.gear, name='gear'),
    path('contacts.html', views.contacts, name='contacts'),
]