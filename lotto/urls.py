from django.urls import path
from . import views

app_name = 'lotto'

urlpatterns = [
    path('', views.home, name='home'),
    path('buy/', views.buy_ticket, name='buy_ticket'),
    path('my-tickets/', views.my_tickets, name='my_tickets'),
    path('draw/', views.create_draw, name='create_draw'),  # 관리자용
    path('result/<int:round>/', views.draw_result, name='draw_result'),
    path('sales/', views.sales_report, name='sales_report'),
]
