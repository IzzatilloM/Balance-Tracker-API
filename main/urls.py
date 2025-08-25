from django.urls import path
from .views import *

urlpatterns = [
    path('incomes/', IncomeListCreateAPIView.as_view()),
    path('expenses/', ExpenseListCreateAPIView.as_view()),
    path('expenses/<int:pk>/', ExpenseRetrieveUpdateDestroyAPIView.as_view()),
    path('incomes/<int:pk>/', IncomeRetrieveUpdateDestroyAPIView.as_view()),

]