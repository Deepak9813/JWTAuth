from django.urls import path
from authx.views.user_registration_view import UserRegistrationApiView
from authx.views.user_login_view import UserLoginApiView
from authx.views.user_logout_view import UserLogoutApiView
from authx.views.user_profile_view import UserProfileApiView
from authx.views.user_change_password_view import ChangePasswordApiView
from authx.views.user_reset_password_view import UserPasswordResetEmailSendApiView, UserPasswordResetApiView
from authx.views.token_refresh_view import TokenRefreshApiView

urlpatterns = [
    path('register/', UserRegistrationApiView.as_view(), name='register'),
    path('login/', UserLoginApiView.as_view(), name='login'),
    path('logout/', UserLogoutApiView.as_view(), name='logout'),
    path('refresh-token/', TokenRefreshApiView.as_view(), name='refresh-token'),
    path('profile/', UserProfileApiView.as_view(), name="profile"),
    path('change-password/', ChangePasswordApiView.as_view(), name='user-change-password'),
    path('email-send-reset-password/', UserPasswordResetEmailSendApiView.as_view(), name='email-send-reset-password'),
    path('reset-password/<uid>/<token>/', UserPasswordResetApiView.as_view(), name='reset-password'),
]
