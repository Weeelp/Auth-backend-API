from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('authentication.urls')),
    path('api/business/', include('business.urls')), 
    path('api/users/', include('users.urls')), 
]

