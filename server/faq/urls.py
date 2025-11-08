from django.urls import path
from .views import HealthFAQView

urlpatterns = [
    path('ask/', HealthFAQView.as_view(), name='health-faq'),
]
