from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.views.generic import ListView, FormView, UpdateView
from django.contrib import messages
from django.urls import reverse_lazy
from django.shortcuts import render
from .models import MonthlyFinance
from .forms import MonthlyFinanceForm


class MonthlyFinanceListView(LoginRequiredMixin, ListView):
    login_url = reverse_lazy('accounts:login')
    template_name = "monthly_finance_list.html"
    context_object_name = "records"

    def get_queryset(self):
        """
        Return a list of dictionaries with all financial calculations and running balance.
        Each dict includes the pk for reverse URL usage.
        """
        records = MonthlyFinance.objects.order_by('month')
        running_balance = 0
        display_records = []

        for record in records:
            total_ksh = (record.total_usd_received or 0) * (record.conversion_rate or 0)
            total_expenditure = sum([
                record.pastor_token or 0,
                record.conference or 0,
                record.seminar or 0,
                record.miscellaneous or 0
            ])
            running_balance += total_ksh + (record.total_tithe_received or 0) - total_expenditure

            display_records.append({
                "month": record.month,
                "total_usd": record.total_usd_received,
                "total_ksh": total_ksh,
                "total_expenditure": total_expenditure,
                "total_tithe": record.total_tithe_received,
                "balance": running_balance,
                "pk": record.pk,  # MUST include pk for edit link
                "notes": record.notes or "-"
            })

        return display_records


class MonthlyFinanceCreateView(LoginRequiredMixin, FormView):
    login_url = reverse_lazy('accounts:login')
    template_name = "monthly_finance_form.html"
    form_class = MonthlyFinanceForm
    success_url = reverse_lazy('financial:monthly_finance_list')

    def form_valid(self, form):
        record = form.save()
        messages.success(
            self.request,
            f"Record for {record.month.strftime('%B %Y')} added successfully!"
        )
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "There was an error adding the record.")
        return super().form_invalid(form)


class MonthlyFinanceUpdateView(LoginRequiredMixin, UpdateView):
    login_url = reverse_lazy('accounts:login')
    model = MonthlyFinance
    form_class = MonthlyFinanceForm
    template_name = "monthly_finance_form.html"
    success_url = reverse_lazy('financial:monthly_finance_list')

    def form_valid(self, form):
        record = form.save()
        messages.success(
            self.request,
            f"Record for {record.month.strftime('%B %Y')} updated successfully!"
        )
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "There was an error updating the record.")
        return super().form_invalid(form)


class FinancialDashboardView(LoginRequiredMixin, View):
    login_url = reverse_lazy('accounts:login')
    template_name = "financial_dashboard.html"

    def get(self, request):
        records = MonthlyFinance.objects.order_by('month')
        running_balance = 0
        total_usd = 0
        total_ksh = 0
        total_expenditure = 0
        total_tithe = 0

        for record in records:
            ksh = (record.total_usd_received or 0) * (record.conversion_rate or 0)
            expenditure = (
                (record.pastor_token or 0) +
                (record.conference or 0) +
                (record.seminar or 0) +
                (record.miscellaneous or 0)
            )
            running_balance += ksh + (record.total_tithe_received or 0) - expenditure

            total_usd += record.total_usd_received or 0
            total_ksh += ksh
            total_expenditure += expenditure
            total_tithe += record.total_tithe_received or 0

        context = {
            "total_usd": total_usd,
            "total_ksh": total_ksh,
            "total_expenditure": total_expenditure,
            "total_tithe": total_tithe,
            "balance_carried_forward": running_balance,
        }
        return render(request, self.template_name, context)


class MonthlyFinancePrintView(LoginRequiredMixin, View):
    """
    Prints all monthly records with running balance and notes.
    """
    login_url = reverse_lazy('accounts:login')
    template_name = "monthly_finance_print.html"

    def get(self, request, pk=None):
        """
        If pk is provided, print only that month.
        Otherwise, print all months.
        """
        if pk:
            records = MonthlyFinance.objects.filter(pk=pk).order_by('month')
        else:
            records = MonthlyFinance.objects.order_by('month')

        running_balance = 0
        display_records = []

        for record in records:
            total_ksh = (record.total_usd_received or 0) * (record.conversion_rate or 0)
            total_expenditure = (
                (record.pastor_token or 0) +
                (record.conference or 0) +
                (record.seminar or 0) +
                (record.miscellaneous or 0)
            )
            running_balance += total_ksh + (record.total_tithe_received or 0) - total_expenditure

            display_records.append({
                "month": record.month,
                "total_usd_received": record.total_usd_received,
                "total_ksh": total_ksh,
                "total_expenditure": total_expenditure,
                "total_tithe_received": record.total_tithe_received,
                "balance_carried_forward": running_balance,
                "notes": record.notes or "-"
            })

        return render(request, self.template_name, {"records": display_records})
