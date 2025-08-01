from rest_framework import serializers 
from django.contrib.auth.models import User

class userserializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id',  'email', 'username']


class Registerserserializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [  'email', 'username','password']
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user
    
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True, required=True)

class EmailInputSerializer(serializers.Serializer):
    content = serializers.CharField(write_only=True, required=True)