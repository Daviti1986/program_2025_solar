from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()


class ContactForm(forms.Form):
    fullname = forms.CharField()
    email    = forms.EmailField()
    content  = forms.CharField()

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if not "gmail.com" in email:
            raise forms.validationError("Email has to be gmail.com")

        return email



class LoginForm(forms.Form):

    username = forms.CharField()
    password = forms.CharField(widget = forms.PasswordInput)


class RegisterForm(forms.Form):

    username = forms.CharField()
    email = forms.EmailField()
    password = forms.CharField(widget = forms.PasswordInput)
    password2 = forms.CharField(widget = forms.PasswordInput)

    def clean_username(self):
        username = self.cleaned_data.get("usename")
        qs = User.objects.filter(username = username)
        if qs.exists():
            raise forms.validationError("Username is taken ")
        return usename


    def clean_email(self):
        email = self.cleaned_data.get("email")
        qs = User.objects.filter(email = email)
        if qs.exists():
            raise forms.validationError("Email is taken ")
        return email


    def clean(self):
        data = self.cleaned_data
        password = self.cleaned_data.get("password")
        password2 = self.cleaned_data.get("password2")
        if password2 != password:
            raise forms.validationError(" Password must match. ")
        return data