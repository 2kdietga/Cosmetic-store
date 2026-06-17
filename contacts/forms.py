from django import forms

from .models import ContactRequest


class ContactRequestForm(forms.ModelForm):
    class Meta:
        model = ContactRequest
        fields = ['full_name', 'phone', 'note']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'cs-input', 'placeholder': 'Họ tên'}),
            'phone': forms.TextInput(attrs={'class': 'cs-input', 'placeholder': 'Số điện thoại'}),
            'note': forms.Textarea(attrs={'class': 'cs-input', 'placeholder': 'Sản phẩm quan tâm hoặc ghi chú', 'rows': 4}),
        }
