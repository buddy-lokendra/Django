from django import forms

class RegisterForm(forms.Form):
    username = forms.CharField(
        max_length=50,
        label="Username",
        help_text="Username unique hona chahiye",
        widget=forms.TextInput(attrs={
            # 'class': 'form-control',
            # 'placeholder': 'Enter username'
        })
    )

    email = forms.EmailField(
        label="Email Address",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter email'
        })
    )

    password = forms.CharField(
        label="Password",
        help_text="Minimum 6 characters",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter password'
        })
    )
