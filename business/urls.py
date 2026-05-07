from django.urls import path
from .views import MySecretDataView, GoodsActionView
urlpatterns = [
    path('secret/', MySecretDataView.as_view(), name='secret-data'),
    path('goods/', GoodsActionView.as_view(), name='goods-action'),
]
