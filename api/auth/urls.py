from api.auth.views import APILoginView, APIRefreshView, FreelancerRegistrationView, ClientRegistrationView
from django.urls import path


urlpatterns = [
    path('login/', APILoginView.as_view(), name='token_obtain_pair'),
    path('login-refresh/', APIRefreshView.as_view(), name='token_refresh'),

    # 
    path('freelancer-registration/', FreelancerRegistrationView.as_view(), name="freelancer_registration"),
    path('client-registration/', ClientRegistrationView.as_view(), name="client_registration"),
    
]