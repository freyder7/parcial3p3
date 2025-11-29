from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile


class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Usuario',
            'required': True
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Contraseña',
            'required': True
        })
    )


class RegisterForm(UserCreationForm):
    nombre = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Nombre'
        })
    )
    apellido = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Apellido'
        })
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'Correo electrónico'
        })
    )
    username = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Usuario'
        })
    )
    genero = forms.ChoiceField(
        choices=UserProfile.GENDER_CHOICES,
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-input'
        }),
        label='Género'
    )
    edad = forms.IntegerField(
        required=True,
        widget=forms.NumberInput(attrs={
            'class': 'form-input',
            'placeholder': 'Edad',
            'min': '18',
            'max': '120'
        })
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Contraseña'
        }),
        label='Contraseña'
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Confirmar contraseña'
        }),
        label='Confirmar contraseña'
    )

    class Meta:
        model = User
        fields = ('username', 'nombre', 'apellido', 'email', 'genero', 'edad', 'password1', 'password2')
    def save(self, commit=True):
        # Use the commit flag passed in; default to True so calling form.save() persists the user.
        user = super().save(commit=commit)
        # Update first/last name on the user object (ensure it's saved when commit=True)
        user.first_name = self.cleaned_data.get('nombre', '')
        user.last_name = self.cleaned_data.get('apellido', '')

        if commit:
            user.save()
            UserProfile.objects.create(
                user=user,
                nombre=self.cleaned_data.get('nombre', ''),
                apellido=self.cleaned_data.get('apellido', ''),
                genero=self.cleaned_data.get('genero', ''),
                edad=self.cleaned_data.get('edad', None)
            )
        else:
            # If not committing, leave user unsaved so caller can save later
            pass

        return user
