from django.db import transaction
from users.models import User, FreelancerProfile, ClientProfile
from django.contrib.auth.hashers import make_password
from rest_framework import serializers

class FreelancerRegistrationSerializer(serializers.Serializer):
    first_name = serializers.CharField(min_length=3, write_only=True)
    last_name = serializers.CharField(min_length=3, write_only=True)

    email = serializers.EmailField(write_only=True)
    password = serializers.CharField(write_only=True, required=True, min_length=8)
    
    message = serializers.CharField(default="", read_only=True)

    def validate_email(self, email):
        # super().validate_email(email)
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError("User with this email already exists!")
        
        return email


    @transaction.atomic
    def create(self, validated_data:dict):
        # TODO::
        validated_data["password"] = make_password(validated_data["password"]) 
        validated_data["role"] = "FREELANCER"

        # CREATE ACTION 
        object = User(**validated_data)
        # object.role =  "FREELANCER"
        object.save() # Create new user instance
        # CREATE ACTION 


        # CREATE ACTION 
        FreelancerProfile.objects.create(
            user = object,
            full_name = object.get_full_name(),
            hourly_rate = 0,
        )
        # CREATE ACTION 

        return {"message":"Signed Up Successfully!"}


class ClientRegistrationSerializer(serializers.Serializer):
    first_name = serializers.CharField(min_length=3, write_only=True)
    last_name = serializers.CharField(min_length=3, write_only=True)

    email = serializers.EmailField(write_only=True)
    password = serializers.CharField(write_only=True, required=True, min_length=8)
    
    message = serializers.CharField(default="", read_only=True)

    def validate_email(self, email):
        # super().validate_email(email)
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError("User with this email already exists!")
        
        return email


    @transaction.atomic
    def create(self, validated_data:dict):
        # TODO::
        validated_data["password"] = make_password(validated_data["password"]) 
        validated_data["role"] = "CLIENT"

        # CREATE ACTION 
        object = User(**validated_data)
        # object.role =  "CLIENT"
        object.save() # Create new user instance
        # CREATE ACTION 


        # CREATE ACTION 
        ClientProfile.objects.create(
            user = object,
        )
        # CREATE ACTION 

        return {"message":"Signed Up Successfully!"}


