from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from rest_framework.permissions import IsAuthenticated
from users.models import UserProfile, OTP
import random

class RegisterView(APIView):
    authentication_classes = []
    permission_classes = []

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def post(self, request):
        full_name = request.data.get('fullName')
        email = request.data.get('email')
        password1 = request.data.get('password1')
        password2 = request.data.get('password2')

        if not full_name or not email or not password1 or not password2:
            return Response({'error': 'All fields required'}, status=status.HTTP_400_BAD_REQUEST)

        if password1 != password2:
            return Response({'error': 'Passwords do not match'}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(email=email).exists():
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.create_user(username=email, email=email, password=password1, is_active=True, first_name=full_name)

        return Response({'message': 'User registered successfully'}, status=status.HTTP_201_CREATED)

class OwnerRegisterView(APIView):
    authentication_classes = []
    permission_classes = []
    parser_classes = [MultiPartParser, FormParser]

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def post(self, request):
        print("Received data:", request.data)
        # User fields
        email = request.data.get('email')
        password1 = request.data.get('password1')
        password2 = request.data.get('password2')

        # Restaurant fields
        restaurant_name = request.data.get('restaurant_name')
        address = request.data.get('address')
        cuisines = request.data.get('cuisines')
        capacity = request.data.get('capacity')
        opening_time = request.data.get('opening_time')
        closing_time = request.data.get('closing_time')
        home_delivery = request.data.get('home_delivery') == 'true'
        veg_non_veg = request.data.get('veg_non_veg')

        print(f"Parsed: email={email}, restaurant_name={restaurant_name}, capacity={capacity}, opening_time={opening_time}, closing_time={closing_time}, home_delivery={home_delivery}, veg_non_veg={veg_non_veg}")

        required_fields = {
            'email': email, 'password1': password1, 'password2': password2,
            'restaurant_name': restaurant_name, 'address': address,
            'cuisines': cuisines, 'capacity': capacity,
            'opening_time': opening_time, 'closing_time': closing_time,
            'veg_non_veg': veg_non_veg
        }
        missing_fields = [field for field, value in required_fields.items() if not value]

        if missing_fields:
            print(f"Missing fields: {missing_fields}")
            return Response({'error': f'Missing fields: {", ".join(missing_fields)}'}, status=status.HTTP_400_BAD_REQUEST)

        if password1 != password2:
            return Response({'error': 'Passwords do not match'}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(email=email).exists():
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.create_user(username=email, email=email, password=password1, is_active=True)
        profile = UserProfile.objects.create(user=user, is_owner=True)

        from restaurants.models import Restaurant
        try:
            image = request.FILES.get('image')
            restaurant = Restaurant.objects.create(
                name=restaurant_name,
                location=address,
                cuisines=cuisines,
                image=image,
                capacity=int(capacity),
                opening_time=opening_time,
                closing_time=closing_time,
                home_delivery=home_delivery,
                veg_non_veg=veg_non_veg,
                owner=profile
            )
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response({'message': 'Owner registered successfully with restaurant'}, status=status.HTTP_201_CREATED)

class LoginView(APIView):
    authentication_classes = []
    permission_classes = []

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def post(self, request):
        # Frontend sends 'email' key, but it could be username or email
        login_input = request.data.get('email')
        password = request.data.get('password')

        if not login_input or not password:
            return Response({'error': 'Username/Email and password required'}, status=status.HTTP_400_BAD_REQUEST)

        # 1. Try to authenticate assuming input is a username
        user = authenticate(request, username=login_input, password=password)

        # 2. If valid email format and authentication failed, try to lookup user by email
        if user is None and '@' in login_input:
            try:
                user_obj = User.objects.get(email=login_input)
                # Found user by email, now try to authenticate with their actual username
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                pass

        if user is not None:
            if user.is_active:
                login(request, user)
                is_owner = hasattr(user, 'userprofile') and user.userprofile.is_owner
                return Response({'message': 'Login successful', 'user_id': user.id, 'is_owner': is_owner}, status=status.HTTP_200_OK)
            else:
                return Response({'error': 'Account not activated'}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_400_BAD_REQUEST)

from rest_framework.authentication import SessionAuthentication, BasicAuthentication

class CsrfExemptSessionAuthentication(SessionAuthentication):
    def enforce_csrf(self, request):
        return  # To not perform the csrf check

class CurrentUserView(APIView):
    # permission_classes = [IsAuthenticated]  # Temporarily disabled for testing
    authentication_classes = [CsrfExemptSessionAuthentication, BasicAuthentication]

    parser_classes = [MultiPartParser, FormParser]

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def get(self, request):
        if request.user.is_authenticated:
            user = request.user
            # Ensure userprofile exists
            if not hasattr(user, 'userprofile'):
                UserProfile.objects.create(user=user)
            
            profile = user.userprofile
            print(f"Current user: {user.username}, profile_id: {profile.id}")
            return Response({
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'phone': profile.phone,
                'address': profile.address,
                'profile_id': profile.id,
                'is_owner': profile.is_owner,
                'profile_picture': request.build_absolute_uri(profile.profile_picture.url) if profile.profile_picture else None,
            })
        else:
            return Response({'message': 'Not authenticated'})

    def put(self, request):
        if not request.user.is_authenticated:
            return Response({'error': 'Not authenticated'}, status=status.HTTP_401_UNAUTHORIZED)
        
        user = request.user
        if not hasattr(user, 'userprofile'):
            UserProfile.objects.create(user=user)
            
        data = request.data
        
        # Update User model fields
        if 'first_name' in data:
            user.first_name = data['first_name']
        if 'last_name' in data:
            user.last_name = data['last_name']
        user.save()
        
        # Update UserProfile model fields
        profile = user.userprofile
        if 'phone' in data:
            profile.phone = data['phone']
        if 'address' in data:
            profile.address = data['address']
        if 'profile_picture' in request.FILES:
            profile.profile_picture = request.FILES['profile_picture']
            
        profile.save()
        
        return Response({'message': 'Profile updated successfully'}, status=status.HTTP_200_OK)

class LogoutView(APIView):
    authentication_classes = []
    permission_classes = []

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def post(self, request):
        logout(request)
        return Response({'message': 'Logged out successfully'}, status=status.HTTP_200_OK)

from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth.tokens import default_token_generator

class RequestPasswordResetView(APIView):
    authentication_classes = []
    permission_classes = []

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def post(self, request):
        email = request.data.get('email')
        if not email:
            return Response({'error': 'Email is required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            # Check for dummy user logic if expected in tests, but otherwise return generic success or specific error
            # To avoid enumerating emails, standard practice is to return success effectively.
            # But for this dev env, specific error is fine.
            return Response({'error': 'User with this email does not exist'}, status=status.HTTP_404_NOT_FOUND)

        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)
        reset_link = f"http://localhost:3000/reset-password/{uid}/{token}/"

        try:
            send_mail(
                'Password Reset Request',
                f'Click the link to reset your password: {reset_link}',
                settings.DEFAULT_FROM_EMAIL,
                [email],
                fail_silently=False,
            )
            return Response({'message': 'Password reset link sent to email'}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class ResetPasswordView(APIView):
    authentication_classes = []
    permission_classes = []

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def post(self, request, uidb64, token):
        password = request.data.get('password')
        confirm_password = request.data.get('confirm_password')

        if not password or not confirm_password:
            return Response({'error': 'Both fields are required'}, status=status.HTTP_400_BAD_REQUEST)

        if password != confirm_password:
            return Response({'error': 'Passwords do not match'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            uid = force_str(urlsafe_base64_decode(uidb64))
            user = User.objects.get(pk=uid)
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            return Response({'error': 'Invalid link'}, status=status.HTTP_400_BAD_REQUEST)

        if default_token_generator.check_token(user, token):
            user.set_password(password)
            user.save()
            return Response({'message': 'Password reset successful'}, status=status.HTTP_200_OK)
        else:
            return Response({'error': 'Invalid or expired token'}, status=status.HTTP_400_BAD_REQUEST)

class GenerateOTPView(APIView):
    authentication_classes = []
    permission_classes = []

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def post(self, request):
        email = request.data.get('email')
        mobile = request.data.get('mobile')

        if not email and not mobile:
            return Response({'error': 'Email or Mobile number is required'}, status=status.HTTP_400_BAD_REQUEST)
        
        user = None
        if email:
            try:
                user = User.objects.get(email=email)
            except User.DoesNotExist:
                # Fallback: Try looking up by username
                try:
                    user = User.objects.get(username=email)
                except User.DoesNotExist:
                    return Response({'error': 'User with this email/username does not exist'}, status=status.HTTP_404_NOT_FOUND)
        elif mobile:
            try:
                # Ensure mobile is treated as string
                mobile = str(mobile)
                profile = UserProfile.objects.get(phone=mobile)
                user = profile.user
            except UserProfile.DoesNotExist:
                return Response({'error': 'User with this mobile number does not exist'}, status=status.HTTP_404_NOT_FOUND)
        
        # Generate 6-digit OTP
        otp_code = str(random.randint(100000, 999999))
        
        # Save OTP (update existing or create new)
        OTP.objects.update_or_create(user=user, defaults={'otp_code': otp_code})
        
        # Simulate sending
        target = email if email else mobile
        print(f"========================================")
        print(f"OTP for {target}: {otp_code}")
        print(f"========================================")
        
        return Response({'message': f'OTP sent to {target}.'}, status=status.HTTP_200_OK)

class VerifyOTPView(APIView):
    authentication_classes = []
    permission_classes = []

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def post(self, request):
        email = request.data.get('email')
        mobile = request.data.get('mobile')
        otp_entered = request.data.get('otp')
        
        if (not email and not mobile) or not otp_entered:
            return Response({'error': 'Email/Mobile and OTP are required'}, status=status.HTTP_400_BAD_REQUEST)
            
        try:
            user = None
            if email:
                try:
                    user = User.objects.get(email=email)
                except User.DoesNotExist:
                    # Fallback: Try looking up by username
                    user = User.objects.get(username=email)
            elif mobile:
                mobile = str(mobile)
                user = UserProfile.objects.get(phone=mobile).user
                
            otp_record = OTP.objects.get(user=user)
        except (User.DoesNotExist, UserProfile.DoesNotExist, OTP.DoesNotExist):
            return Response({'error': 'Invalid Credentials or OTP'}, status=status.HTTP_400_BAD_REQUEST)
            
        if otp_record.otp_code == otp_entered:
            # Login the user
            login(request, user)
            
            # Clear OTP after successful use
            otp_record.delete()
            
            is_owner = False
            if hasattr(user, 'userprofile'):
                is_owner = user.userprofile.is_owner
                
            return Response({
                'message': 'Login successful',
                'is_owner': is_owner,
                'username': user.username,
                'email': user.email
            }, status=status.HTTP_200_OK)
        else:
            return Response({'error': 'Invalid OTP'}, status=status.HTTP_400_BAD_REQUEST)
