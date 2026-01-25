from django.urls import path
from . import views

urlpatterns = [
    path('members/', views.members, name='members'),
    path("hello_api",views.hello_api,name="hello_api"),
    path("regserializer",views.regserializer,name="regserializer"),
    path("userlogin",views.userlogin,name="userlogin"),
    path("joblist",views.joblist,name="joblist"),
    path("applyjob",views.applyjob,name="applyjob")


    

    

]