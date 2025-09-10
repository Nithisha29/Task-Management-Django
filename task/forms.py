from django import forms
from .models import Task
from datetime import datetime

current_datetime=datetime.now().strftime('%Y-%m-%dT%H:%M')

class TaskForm(forms.ModelForm):
   
     class Meta:
        model = Task
        fields = '__all__' # ['title', 'endline_date', 'description', 'status', 'image']
        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Enter task details...'
            }),
            'image': forms.ClearableFileInput(attrs={
                 'accept': 'image/*',
            }),
            'endline_date' : forms.DateTimeInput(attrs={
                'type': 'datetime-local',
               
                'min': current_datetime,
            }),
            'user':forms.TextInput(attrs={
                'type':'hidden',
            }),
        }