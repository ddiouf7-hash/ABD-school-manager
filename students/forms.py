from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "first_name", "last_name", "email",
            "age", "classe", "phone",
        ]

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone:
            phone = phone.replace(' ', '')
            if not phone.isdigit() or len(phone) != 9:
                raise forms.ValidationError("Le téléphone doit contenir exactement 9 chiffres.")
        return phone