from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.exceptions import TokenError
from .models import *
from django.contrib.sites.shortcuts import get_current_site
from django.urls import reverse
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.utils.encoding import smart_bytes, force_str, smart_str, DjangoUnicodeDecodeError
from .serializers import *
from django.core.mail import send_mail
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
from allauth.socialaccount.providers.oauth2.client import OAuth2Client
from dj_rest_auth.registration.views import SocialLoginView
from urllib.parse import urljoin
from django.shortcuts import render
from django.db import transaction
from django.views import View
import os, requests


## Register / Sign up
class RegisterView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        
        try:
            with transaction.atomic():

                password = request.data['password']

                if request.data.get('email') == 'admin@gmail.com':
                    raise ValidationError("Saving with this email is not allowed.")

                if not request.data.get('confirm_password'):
                    return Response({"error": "Confirm Password is required"}, status=status.HTTP_400_BAD_REQUEST) 
                else: 
                    confirm_pass = request.data['confirm_password']

                serializer = self.get_serializer(data=request.data)
                email = request.data['email']
            
                user = CustomUser.objects.filter(email__iexact=email).first()
                if password != confirm_pass:
                    return Response({"error": "Passwords do not match"}, status=status.HTTP_400_BAD_REQUEST)
                elif user:
                    return Response({"error": "Email already exists"}, status=status.HTTP_400_BAD_REQUEST)
                else:
                    serializer.is_valid(raise_exception=True)
                    user = serializer.save()
                    refresh = RefreshToken.for_user(user)
                    return Response({
                        "user": {"email": user.email},
                        "refresh": str(refresh),
                        "access": str(refresh.access_token),
                    }, status=status.HTTP_201_CREATED)
                
                Profile.objects.create(user=user)

        except ValidationError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

# Login
class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

# logout
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get("refresh")
            if not refresh_token:
                return Response({"error": "Refresh token is required"}, status=status.HTTP_400_BAD_REQUEST)
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"message": "Successfully logged out"}, status=status.HTTP_205_RESET_CONTENT)
        except TokenError as e:
            return Response({"error": f"Invalid refresh token: {str(e)}"}, status=status.HTTP_400_BAD_REQUEST)

## RESET PASSWORD WITH LINK

class RequestPasswordReset(generics.GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = ResetPasswordRequestSerializer

    def post(self, request):
        print("inside the view")
        serializer = self.serializer_class(data=request.data)
        email = request.data['email']
        print("email", email)
        user = CustomUser.objects.filter(email__iexact=email).first()
        print("user", user)

        if user:
            token_generator = PasswordResetTokenGenerator()
            print("token generator", token_generator)
            token = token_generator.make_token(user) 
            print("token", token)
            reset = PasswordReset(email=email, token=token)
            print("reset", reset)
            reset.save()

            reset_url = f"{os.environ['PASSWORD_RESET_BASE_URL']}/{token}"

            print("URL", reset_url)
            return Response({'success': 'We have sent you a link to reset your password'}, status=status.HTTP_200_OK)
        else:
            return Response({"error": "User with credentials not found"}, status=status.HTTP_404_NOT_FOUND)

class ResetPassword(generics.GenericAPIView):
    serializer_class = ResetPasswordSerializer
    permission_classes = []

    def post(self, request, token):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        
        new_password = data['new_password']
        confirm_password = data['confirm_password']
        
        if new_password != confirm_password:
            return Response({"error": "Passwords do not match"}, status=400)
        
        reset_obj = PasswordReset.objects.filter(token=token).first()
        
        if not reset_obj:
            return Response({'error':'Invalid token'}, status=400)
        
        user = CustomUser.objects.filter(email=reset_obj.email).first()
        
        if user:
            user.set_password(request.data['new_password'])
            user.save()
            
            reset_obj.delete()
            
            return Response({'success':'Password updated'})
        else: 
            return Response({'error':'No user found'}, status=404)

## FORGOT AND RESET PASSWORD WITH EMAIL THROUGH LINK 

class RequestPasswordResetEmail(generics.GenericAPIView):
    queryset = CustomUser.objects.all()
    serializer_class=ResetPasswordViaEmailSerializer
    def post(self, request):

        serializer = self.serializer_class(data=request.data)
        email = request.data['email']

        if CustomUser.objects.filter(email=email).exists():
            user = CustomUser.objects.get(email=email)
            uidb64 = urlsafe_base64_encode(smart_bytes(user.id) )
            token = PasswordResetTokenGenerator().make_token(user)

            current_site=get_current_site(request=request).domain
            realtivelink = reverse('password-reset',kwargs={'uidb64':uidb64,'token':token})
                
            absurl='http://'+current_site+realtivelink
            send_mail(
                'Password Reset Request',
                'Hi, \nUse link below to reset your password \n' + absurl,
                settings.EMAIL_HOST_USER,
                [user.email],
                fail_silently=False
            )

        return Response({'successfully':'check your email to reset your password'},status=status.HTTP_200_OK)

class PasswordTokenCheckAPIView(generics.GenericAPIView):
    def get(self, request, uidb64,token):
        try:
            id= smart_str(urlsafe_base64_decode(uidb64))
            user= CustomUser.objects.get(id=id)
            if not PasswordResetTokenGenerator().check_token(user,token):
                return Response({'error':'token is not valid, please check the new one'},status=status.HTTP_401_UNAUTHORIZED)
            return Response({'success':True, 'message':'Credential Valid','uidb64':uidb64, 'token':token},status=status.HTTP_200_OK)


        except DjangoUnicodeDecodeError as indentifier:
            return Response({'error':'token is not valid, please check the new one'},status=status.HTTP_401_UNAUTHORIZED)

class SetNewPasswordAPIView(generics.GenericAPIView):
    queryset = CustomUser.objects.all()
    serializer_class=ResetPasswordSerializer

    def patch(self, request):
        serializer=self.serializer_class(data=request.data)

        serializer.is_valid(raise_exception=True)

        return Response({'success':True, 'message':'Password is reset successfully'},status=status.HTTP_200_OK)

## FORGOT PASSWORD AND RESET WITH EMAIL THROUGH OTP

class PasswordResetRequestAPIView(APIView):
    permission_classes = []

    def post(self, request):
        serializer = PasswordResetRequestSerializer(data=request.data)
        if serializer.is_valid():
            return Response(
                {"success": True, "message": "OTP sent to email."}, 
                status=status.HTTP_200_OK
            )
        return Response(
            {"success": False, "errors": serializer.errors}, 
            status=status.HTTP_400_BAD_REQUEST
        )

class OTPVerificationAPIView(APIView):
    permission_classes = []

    def post(self, request):
        serializer = OTPVerificationSerializer(data=request.data)
        if serializer.is_valid():
            return Response(
                {"success": True, "message": "OTP verified successfully."},
                status=status.HTTP_200_OK,
            )
        return Response(
            {"success": False, "errors": serializer.errors},
                    status=status.HTTP_400_BAD_REQUEST,
            )

class PasswordResetAPIView(APIView):
    permission_classes = []

    def post(self, request):
        if not request.data.get('confirm_password'):
            return Response({"error": "Confirm Password is required"}, status=status.HTTP_400_BAD_REQUEST) 
        else: 
            confirm_pass = request.data['confirm_password']
        serializer = PasswordResetSerializer(data=request.data)
        if serializer.is_valid():
            if serializer.validated_data['new_password'] != confirm_pass:
                return Response({"error": "Passwords do not match"}, status=status.HTTP_400_BAD_REQUEST)
            else:
                serializer.save()
                return Response(
                    {"success": True, "message": "Password reset successfully."},
                    status=status.HTTP_200_OK,
                )
        return Response(
            {"success": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )

## GOOGLE LOGIN INTEGRATION VIEWS

class SafeOAuth2Client(OAuth2Client):
    def __init__(self, *args, **kwargs):
        kwargs.pop("scope_delimiter", None)  # Avoid duplicate
        kwargs.pop("callback_url", None)     # Avoid duplicate
        super().__init__(*args, **kwargs)
class GoogleLogin(SocialLoginView):
    adapter_class = GoogleOAuth2Adapter
    callback_url = settings.GOOGLE_OAUTH_CALLBACK_URL
    client_class = SafeOAuth2Client  # ✅ Custom safe subclass

class GoogleLoginCallback(APIView):
    def get(self, request, *args, **kwargs):

        code = request.GET.get("code")

        if code is None:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        
        # Remember to replace the localhost:8000 with the actual domain name before deployment
        token_endpoint_url = urljoin("http://localhost:8000", reverse("google_login"))
        response = requests.post(url=token_endpoint_url, data={"code": code})

        return Response(response.json(), status=status.HTTP_200_OK)

class LoginPage(View):
    def get(self, request, *args, **kwargs):
        return render(
            request,
            "login.html",
            {
                "google_callback_uri": settings.GOOGLE_OAUTH_CALLBACK_URL,
                "google_client_id": settings.GOOGLE_OAUTH_CLIENT_ID,
            },
        )






    
    
    
