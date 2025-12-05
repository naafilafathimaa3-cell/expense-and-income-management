from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name="dashboard"),
    path('add/', views.add_transaction, name="add_transaction"),
    path('transactions/', views.transactions_list, name="transactions_list"),
    path('categories/', views.manage_categories, name="manage_categories"),
    path('reports/', views.reports, name="reports"),
    path('export-csv/', views.export_csv, name="export_csv"),
    path('charts/', views.charts, name="charts"),
]
