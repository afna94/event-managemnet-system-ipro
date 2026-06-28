from django import forms

from user.models import User


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name","username","password","email","mobile"]

        widgets = {
            "first_name":forms.widgets.TextInput(attrs={"class": "form-control","placeholder":"Full name"}),
            "username":forms.widgets.TextInput(attrs={"class": "form-control","placeholder":"Username"}),
            "password":forms.widgets.PasswordInput(attrs={"class": "form-control","placeholder":"Password"}),
            "email":forms.widgets.EmailInput(attrs={"class": "form-control","placeholder":"Email"}),
            "mobile":forms.widgets.NumberInput(attrs={"class": "form-control","placeholder":"Mobile"}),

        }
