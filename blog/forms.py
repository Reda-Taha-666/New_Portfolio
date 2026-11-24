from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل اسمك الكريم',
                'required': True,
                'id': 'cName'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'name@example.com',
                'required': True,
                'id': 'cEmail'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'ما رأيك في المحتوى؟ هل لديك تجربة مشابهة أو استفسار؟',
                'required': True,
                'id': 'cMessage'
            }),
        }
        labels = {
            'name': 'الاسم',
            'email': 'البريد الإلكتروني (لن ينشر)',
            'message': 'التعليق أو الاستفسار',
        }
