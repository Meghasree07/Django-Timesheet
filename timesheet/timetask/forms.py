from django import forms
from .models import Timesheet
class TimesheetForm(forms.ModelForm):
    class Meta:
        model = Timesheet
        fields= '__all__'
        widgets={
            'entry_date':forms.DateInput(attrs={
            'type':'date','class':'form-control'}),
            'project':forms.Select(attrs={'class':'form-control'}),
            'module':forms.Select(attrs={'class':'form-control'}),
            'task':forms.Select(attrs={'class':'form-control'}),
            'hours':forms.NumberInput(attrs={'class':'form-control', 'placeholder':'Enter hours','step':'0.5'}),
            'description':forms.Textarea(attrs={'class':'form-control','rows':3,'placeholder':'Enter Description'}),
        }
                 