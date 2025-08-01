from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
# Create your views here.
from rest_framework import generics
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from django.contrib.auth.models import User
from .serializers import LoginSerializer, Registerserserializer, userserializer, EmailInputSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from rest_framework.response import Response
from .models import EmailPrediction
import joblib
import os
from rest_framework import status
from .extract_features import extract_features
import pandas as pd

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.joblib')  # Update with your model filename
# VECTORIZER_PATH = os.path.join(os.path.dirname(__file__), 'vectorizer.joblib')  # Update with your vectorizer filename

# Load model and vectorizer once (for demo, in production use a better approach for thread safety)
try:
    model = joblib.load(MODEL_PATH)
    # vectorizer = joblib.load(VECTORIZER_PATH)
except Exception:
    model = None
    # vectorizer = None

def predict_email_flag(content):
    if model is None:
        return 'unknown'
    features = extract_features(content)
    pred = model.predict(features)[0]
    return 'flagged' if pred == 1 else 'legitimate'


class registerview(generics.CreateAPIView):
    serializer_class = Registerserserializer
    queryset = User.objects.all()
    permission_classes = [AllowAny,]
    
    
class loginview(generics.GenericAPIView):
    serializer_class = LoginSerializer
    def post(self, request, *args, **kwargs):
        email = request.data.get('email')
        password = request.data.get('password')
        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(username=user_obj.username, password=password)
        except User.DoesNotExist:
            user = None
        if user is not None:
            refresh = RefreshToken.for_user(user)
            user_serializer = userserializer(user)
            
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'user': user_serializer.data
            })
            
        else:
            return Response({'error': 'Invalid credentials'}, status=400)
        
        
class DashboardView(APIView):
    
    permission_classes = [IsAuthenticated,]
    
    def get(self , request):
        user = request.user
        user_serializer = userserializer(user)
        return Response({
            'user': user_serializer.data,
            'message': 'Welcome to the dashboard!'
        })
    
class EmailPredictionView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = EmailInputSerializer(data=request.data)
        if serializer.is_valid():
            content = serializer.validated_data['content']
            prediction = predict_email_flag(content)
            EmailPrediction.objects.create(content=content, prediction=prediction)
            return Response({'prediction': prediction})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
def dashboard_form(request):
    prediction = None
    content = ''
    if request.method == 'POST':
        content = request.POST.get('content', '')
        prediction = predict_email_flag(content)
        EmailPrediction.objects.create(content=content, prediction=prediction)
    return render(request, 'myapp/dashboard.html', {'prediction': prediction, 'content': content})