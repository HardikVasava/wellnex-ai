from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('predictor.urls')),
    path('api/faq/', include('faq.urls')),
    path('api/', include('users.urls'))
]
