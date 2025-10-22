from django.urls import path
from .import views
from .views import adddb, index, payment


urlpatterns = [
    path("", views.index, name="index"),
    path('payment/', views.payment, name="payment"),
    path('payment/adddb/', views.adddb,name="adddb"),
    path('transactions/', views.transactions, name="transaction"),
    path('delete/', views.delete, name="delete"),
    path('delete/transactions/',views.transactions,name="transactions")
    
]
