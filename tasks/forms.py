from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'priority', 'category', 'due_date', 'is_today']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'タスク名を入力', 'class': 'task-input', 'aria-label': 'タスク名'}),
            'priority': forms.Select(attrs={'class': 'task-select', 'aria-label': '重要度'}),
            'category': forms.TextInput(attrs={'placeholder': 'カテゴリ（任意）', 'class': 'task-input', 'aria-label': 'カテゴリ'}),
            'due_date': forms.DateInput(attrs={'type': 'date', 'class': 'task-input', 'placeholder': '期日（任意）', 'aria-label': '期日'}),
            'is_today': forms.CheckboxInput(attrs={'class': 'today-checkbox', 'aria-label': '今日やることにする'}),
        }
