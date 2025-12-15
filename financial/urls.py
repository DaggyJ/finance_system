from django.urls import path
from .views import (
    FinancialDashboardView,
    MonthlyFinanceListView,
    MonthlyFinanceCreateView,
    MonthlyFinanceUpdateView,
    MonthlyFinancePrintView,
)

app_name = 'financial'

urlpatterns = [
    path('dashboard/', FinancialDashboardView.as_view(), name='dashboard'),
    path('monthly-finance/', MonthlyFinanceListView.as_view(), name='monthly_finance_list'),
    path('monthly-finance/add/', MonthlyFinanceCreateView.as_view(), name='monthly_finance_add'),
    path('monthly-finance/<int:pk>/edit/', MonthlyFinanceUpdateView.as_view(), name='monthly_finance_edit'),
    
    # Print all months
    path('monthly-finance/print/', MonthlyFinancePrintView.as_view(), name='monthly_finance_print'),

    # Print a single month
    path('monthly-finance/<int:pk>/print/', MonthlyFinancePrintView.as_view(), name='monthly_finance_print_single'),
]
