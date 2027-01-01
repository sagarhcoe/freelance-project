from users.models import User
from api.auth.serializers import FreelancerRegistrationSerializer, ClientRegistrationSerializer
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from drf_spectacular.utils import extend_schema
from rest_framework import generics

@extend_schema(tags=["Public API(s)"])
class APILoginView(TokenObtainPairView): ...

@extend_schema(tags=["Public API(s)"])
class APIRefreshView(TokenRefreshView): ...

@extend_schema(tags=["SignUp API(s)"])
class FreelancerRegistrationView(generics.CreateAPIView):
    serializer_class = FreelancerRegistrationSerializer
    queryset = User.objects.all()

@extend_schema(tags=["SignUp API(s)"])
class ClientRegistrationView(generics.CreateAPIView):
    serializer_class = ClientRegistrationSerializer
    queryset = User.objects.all()
