from rest_framework import serializers
from accounts.models import User
from django.contrib.auth import password_validation
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User 
        fields = (
            'id',
            'username',
            'email',
            'password',
            'phone_number',
        )

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User 
        fields = ['id','username', 'phone_number', 'role' ]



class ProfileSerializer(serializers.ModelSerializer):
    """ For edit User information """

    class Meta: 
        model = User 
        fields = ['username', 'email', 'phone_number']



class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)


    def validate_old_password(self, value):
        user = self.context['request'].user

        if not user.check_password(value):
            raise serializers.ValidationError('Current password is incorrect!')

        return value


    def validate_new_password(self, value):
        user = self.context['request'].user
        password_validation.validate_password(value, user)


    def save(self, **kwargs):
        user = self.context['request'].user    
        user.set_password(self.validated_data['new_password'])
        user.save(update_fields=['password'])
        return user 



class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()


    def validate_refresh(self, value):
        try: 
            self.token = RefreshToken(value)

        except:
            raise serializers.ValidationError(
                'invalid or expired refresh token'
            )
        
        return value    


    def save(self, **kwargs):
        self.token.blacklist()
    