from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Application, Job
from .serializers import  RegisterSerializer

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
    
@api_view(["GET"])
def userlogin(req):
    username=req.data.get("username")
    password=req.data.get("password")
    try:
            user = User.objects.get(username=username, password=password)
            return Response({"message": "Login Successfully"}, status=200)
    except User.DoesNotExist:
            return Response({"message": "Invalid Credentials"}, status=401)
