from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('authentication.urls')),
    path('api/business/', include('business.urls')), 
]

#http://127.0.0.1:8085/api/business/secret/

# curl -i -X DELETE http://127.0.0.1:8085/api/business/goods/\ -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJleHAiOjE3NzgyNzA1ODYsImlhdCI6MTc3ODE4NDE4Nn0.4hB-ZX3Vncde91BiZ-KuRp5E4NBF8g0gn3kxEmPbnV4"
# curl -i -X DELETE "http://127.0.0.1:8085/api/business/goods/" -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJleHAiOjE3NzgyNzA1ODYsImlhdCI6MTc3ODE4NDE4Nn0.4hB-ZX3Vncde91BiZ-KuRp5E4NBF8g0gn3kxEmPbnV4"
