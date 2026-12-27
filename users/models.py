from utils.user_manager import UserManager
from django.template.defaultfilters import default
from unicodedata import decimal
from utils.models import AbstractBaseModel
from utils.enums import ROLES
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    email = models.EmailField(unique=True)
    username = models.CharField(max_length = 255, unique=True, null=True)

    role = models.CharField(choices = ROLES, max_length = 10, default="USER")

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name"]

    objects = UserManager()

    class Meta:
        db_table = "users"


# Freelancer profile fields:
# - Full name.
# - Profile picture.
# - Professional title.
# - Hourly rate.

# - Skills.
# - Experience.
# - Portfolio.
# - Description.

class FreelancerProfile(AbstractBaseModel):
    user = models.OneToOneField(User, on_delete=models.PROTECT, related_name = "freelancer_profile")

    full_name = models.CharField(max_length = 100)
    profile_picture = models.ImageField(upload_to="freelancer/pps/")
    professional_title = models.CharField(max_length = 50)
    hourly_rate = models.DecimalField(decimal_places=2, max_digits=10)

    skills = models.JSONField(default=list) # ["Python", "Django", "PostgreSQL"]
    experience = models.TextField() # 5+ years of backend development experience
    portfolio = models.JSONField(default=list) # List of project URLs
    description = models.TextField()	# Detailed freelancer introduction
    
    class Meta:
        db_table = "freelancer_profile"


# Client profile fields:
# - Company name.
# - Company logo.
# - Company description.
# - Location.
# - Contact information.

class ClientProfile(AbstractBaseModel):
    user = models.OneToOneField(User, on_delete=models.PROTECT, related_name = "client_profile")

    company_name = models.CharField(max_length = 100)
    company_logo = models.ImageField(upload_to="client/logos/")
    
    company_description = models.TextField() 
    location = models.URLField(max_length=500) # https://maps.app.goo.gl/fVrikHfbcLbm34Xw8 
    contact_information = models.JSONField(default=list) # ["9800000000", "+01-12345678"]
    
    class Meta:
        db_table = "client_profile"
