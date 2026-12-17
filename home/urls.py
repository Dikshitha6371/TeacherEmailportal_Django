from django.urls import path
from . import views

urlpatterns=[
    path('addstudent/',views.addstudent,name='addstudent'),
    path('login/',views.login,name='login') , 
    path('send_email/',views.send_email,name='send_email')  
]