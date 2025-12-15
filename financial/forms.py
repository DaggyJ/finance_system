from django import forms
from .models import MonthlyFinance
from django.utils import timezone

class MonthlyFinanceForm(forms.ModelForm):
    # CharField to handle HTML month input (YYYY-MM)
    month = forms.CharField(
        widget=forms.DateInput(attrs={'type': 'month'}),
        help_text="Select the month for this record"
    )

    class Meta:
        model = MonthlyFinance
        fields = [
            'month',
            'total_usd_received',
            'conversion_rate',
            'pastor_token',
            'conference',
            'seminar',
            'miscellaneous',
            'total_tithe_received',
            'notes'
        ]
        widgets = {
            'total_usd_received': forms.NumberInput(attrs={'step': 0.01}),
            'conversion_rate': forms.NumberInput(attrs={'step': 0.01}),
            'pastor_token': forms.NumberInput(attrs={'step': 0.01}),
            'conference': forms.NumberInput(attrs={'step': 0.01}),
            'seminar': forms.NumberInput(attrs={'step': 0.01}),
            'miscellaneous': forms.NumberInput(attrs={'step': 0.01}),
            'total_tithe_received': forms.NumberInput(attrs={'step': 0.01}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Pre-fill month in YYYY-MM format for editing
        if self.instance and self.instance.pk:
            self.initial['month'] = self.instance.month.strftime('%Y-%m')

    def clean_month(self):
        month_str = self.cleaned_data['month']
        try:
            # Convert YYYY-MM → date object (first day of month)
            month_date = timezone.datetime.strptime(month_str, "%Y-%m").date()
        except ValueError:
            raise forms.ValidationError("Enter a valid month in YYYY-MM format.")

        if month_date > timezone.now().date():
            raise forms.ValidationError("Month cannot be in the future.")

        return month_date

    def clean(self):
        cleaned_data = super().clean()
        month = cleaned_data.get('month')
        # Prevent duplicates only when creating a new record
        if month and self.instance.pk is None:
            if MonthlyFinance.objects.filter(month=month).exists():
                raise forms.ValidationError(
                    f"A record for {month.strftime('%B %Y')} already exists."
                )
        return cleaned_data
