from rest_framework import serializers
from .models import *

class TransitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transit
        fields = '__all__'

        extra_kwargs = {
            'created_at':{
                'read_only':True
            },
            'user':{
                'read_only':True
            },
            'type':{
                'read_only':True
            }
        }

