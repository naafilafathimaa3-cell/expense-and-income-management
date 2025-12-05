from django import forms
from .models import Transaction, Category

# Transaction form
class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['type', 'category', 'amount', 'date', 'description']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'})  # ✔ calendar picker added
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')  # ✔ user எடுக்கும் correct method
        super().__init__(*args, **kwargs)

        # Default: current user categories
        self.fields['category'].queryset = Category.objects.filter(user=user)

        # If user changed type dropdown
        if 'type' in self.data:
            selected_type = self.data.get('type')
            self.fields['category'].queryset = Category.objects.filter(
                user=user, type=selected_type
            )


# Category form
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "type"]
