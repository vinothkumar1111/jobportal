from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Application, Job

class RegisterSerializer(serializers.ModelSerializer):
    email=serializers.EmailField(required=True)  # user module ah use pandrom so email field does not have in user module so we specified manually 
    class Meta:
        model=User
        fields=["username","email","password"]