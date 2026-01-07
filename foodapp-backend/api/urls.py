from django.urls import path, include
from .views import RegisterView, LoginView, CurrentUserView, OwnerRegisterView, LogoutView, RequestPasswordResetView, ResetPasswordView, GenerateOTPView, VerifyOTPView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('owner-register/', OwnerRegisterView.as_view(), name='owner-register'),
    path('login/', LoginView.as_view(), name='login'),
    path('current-user/', CurrentUserView.as_view(), name='current-user'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('password-reset/', RequestPasswordResetView.as_view(), name='password-reset'),
    path('password-reset-confirm/<uidb64>/<token>/', ResetPasswordView.as_view(), name='password-reset-confirm'),
    path('generate-otp/', GenerateOTPView.as_view(), name='generate-otp'),
    path('verify-otp/', VerifyOTPView.as_view(), name='verify-otp'),
    path('', include('restaurants.urls')),
    path('', include('menu.urls')),
    path('', include('orders.urls')),
]