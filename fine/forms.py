from django import forms
from .models import Fine, Payment

class FineForm(forms.ModelForm):
    class Meta:
        model = Fine
        fields = ['title','description','amount','due_date','status']

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['fine','amount','payment_method']
