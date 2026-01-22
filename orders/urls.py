from django.urls import path
from .views import CartAPIView, OrderAPIView

urlpatterns = [
    path('cart/', CartAPIView.as_view()),
    path('checkout/', OrderAPIView.as_view()),
]
