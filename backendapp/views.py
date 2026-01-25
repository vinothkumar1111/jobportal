from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Application, Job
from .serializers import  RegisterSerializer,jobSerializer,ApplicationSerializer
from rest_framework import status

from django.contrib.auth.models import User

def members(req):
    return HttpResponse("Hello world!")


@api_view(["GET"])
def hello_api(req):
    return Response({"message":"hello from django api"})

@api_view(["POST"])
def regserializer(req):
    serializers=RegisterSerializer(data=req.data)
    if serializers.is_valid():
        serializers.save()

        return Response({"Message":"Registered Successfully"})
  

@api_view(["POST"])
def userlogin(request):
    username = request.data.get("username")
    password = request.data.get("password")

    try:
        user = User.objects.get(username=username, password=password)
        print("Login Successfully")
        return Response(
            {"username":user.username,"message": "Login Successfully"},
            status=status.HTTP_200_OK
        )
    
    except User.DoesNotExist:
        print("Login failed")
        return Response(
            {"message": "Invalid Credentials"},
            status=status.HTTP_401_UNAUTHORIZED
        )

@api_view(["GET"])
def joblist(req):
    alljob=Job.objects.all()  # first we retrive the data from db then we do serializer
    alljobser=jobSerializer(alljob,many=True)
    return Response(alljobser.data)

@api_view(["POST"])
def applyjob(req):
    applyser=ApplicationSerializer(data=req.data)
    if applyser.is_valid():
        applyser.save()
        print("Applied successfully")
        return Response({"Message":"Apply Successfully"})
    else:
        return Response({"Message":"Application Error"})