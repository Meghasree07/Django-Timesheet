from django import forms
from .models import Timesheet

class TimesheetForm(forms.ModelForm):
    class Meta:
        model = Timesheet
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'})
        }
        fields = '__all__'
     