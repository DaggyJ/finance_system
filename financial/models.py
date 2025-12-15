from django.db import models
from django.db.models import Max

class MonthlyFinance(models.Model):
    month = models.DateField(
        unique=True,
        help_text="Any date within the month this record represents"
    )

    total_usd_received = models.DecimalField(max_digits=12, decimal_places=2)
    conversion_rate = models.DecimalField(max_digits=10, decimal_places=2)
    total_ksh = models.DecimalField(max_digits=12, decimal_places=2, editable=False, default=0)

    # Expenditure breakdown
    pastor_token = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    conference = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    seminar = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    miscellaneous = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    total_expenditure = models.DecimalField(max_digits=12, decimal_places=2, editable=False, default=0)
    total_tithe_received = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    balance_carried_forward = models.DecimalField(max_digits=12, decimal_places=2, editable=False, default=0)

    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['month']  # chronological order from first to last

    def save(self, *args, **kwargs):
        # Calculate total KSH
        self.total_ksh = (self.total_usd_received or 0) * (self.conversion_rate or 0)

        # Calculate total expenditure from breakdown
        self.total_expenditure = sum([
            self.pastor_token or 0,
            self.conference or 0,
            self.seminar or 0,
            self.miscellaneous or 0
        ])

        # Get previous month's balance
        previous = MonthlyFinance.objects.filter(month__lt=self.month).order_by('-month').first()
        previous_balance = previous.balance_carried_forward if previous else 0

        # Calculate balance carried forward including previous balance
        self.balance_carried_forward = previous_balance + self.total_ksh + (self.total_tithe_received or 0) - self.total_expenditure

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.month.strftime('%B %Y')} — Balance {self.balance_carried_forward:.2f}"
