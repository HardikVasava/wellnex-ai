from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, LoginView, LogoutView

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'login', LoginView, basename='login')
router.register(r'logout', LogoutView, basename='logout')

urlpatterns = [
    path('', include(router.urls)),
]
