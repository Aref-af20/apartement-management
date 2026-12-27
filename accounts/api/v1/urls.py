from django.urls import path
from .views import RegisterView,MeView, UpdateProfileView, ChangePasswordView, LogoutView
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView, TokenVerifyView




urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path('me/', MeView.as_view(), name='me'),
    path('me/update/', UpdateProfileView.as_view(), name='update-profile'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='jwt_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='jwt_verify'),
]
