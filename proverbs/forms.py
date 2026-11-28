from django import forms
from .models import Submission

class SubmissionForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = ["name", "email", "category", "text"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name"}),
            "email": forms.EmailInput(attrs={"placeholder": "Email (optional)"}),
            "text": forms.Textarea(attrs={"placeholder": "Share your proverb...", "rows": 5}),
        }
    def clean_text(self):
        value = self.cleaned_data["text"].strip()
        if len(value) < 8:
            raise forms.ValidationError("Please enter a complete proverb.")
        return value
