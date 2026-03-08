from django.urls import path
from .views import GroceryListCreate, GroceryDetail

urlpatterns = [
    # root endpoint for grocery: /api/grocery/
    path('', GroceryListCreate.as_view()),
    path('items/', GroceryListCreate.as_view()),
    path('items/<int:pk>/', GroceryDetail.as_view()),
]