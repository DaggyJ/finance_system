from django.urls import path
from .views import (
    SignUpView, LoginView, LogoutView,
    ResetPinView, VerifyPinView, SetNewPasswordView,
    manage_users_page, admin_users_list, UserStatusView
)

app_name = "accounts"

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('reset-pin/', ResetPinView.as_view(), name='reset_pin'),
    path('verify-pin/', VerifyPinView.as_view(), name='verify_pin'),
    path('set-password/', SetNewPasswordView.as_view(), name='set_new_password'),

    # Admin user management
    path('manage-users/', manage_users_page, name='manage_users'),
    path('admin-users-list/', admin_users_list, name='admin_users_list'),
    path('user-status/', UserStatusView.as_view(), name='user_status'),
]
