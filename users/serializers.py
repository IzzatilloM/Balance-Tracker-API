from rest_framework import serializers
from .models import *

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'password', 'first_name', 'last_name', 'balance', 'date_joined')

        extra_kwargs = {
            'password':{
                'write_only':True
            },
            'date_joined':{
                'required':False
            }
        }

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class UserDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'password', 'first_name', 'last_name', 'balance', 'date_joined')
