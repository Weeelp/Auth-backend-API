from django.urls import path
from .views import AdminRuleUpdateView

urlpatterns = [
    path('rules/<int:rule_id>/', AdminRuleUpdateView.as_view(), name='update-rule'),
]
