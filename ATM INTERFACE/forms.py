from django import forms

class WithdrawForm(forms.Form):
    amount = forms.DecimalField(label="Enter amount", max_digits=10, decimal_places=2, min_value=1)