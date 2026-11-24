from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل اسمك الكريم',
                'required': True,
                'id': 'contact_name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'name@example.com',
                'required': True,
                'id': 'contact_email'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'اكتب رسالتك أو تفاصيل مشروعك هنا...',
                'required': True,
                'id': 'contact_message'
            }),
        }
        labels = {
            'name': 'الاسم الكريم',
            'email': 'البريد الإلكتروني',
            'message': 'نص الرسالة',
        }
