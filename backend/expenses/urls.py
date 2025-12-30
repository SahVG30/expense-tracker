from django.urls import path
from .views import expense_list, delete_expense

urlpatterns = [
    path('expenses/', expense_list),
    path('expenses/<int:id>/', delete_expense),
]
