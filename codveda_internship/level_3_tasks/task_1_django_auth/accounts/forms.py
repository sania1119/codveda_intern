from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile


class UserRegisterForm(UserCreationForm):
    """
    Extends standard Django registration to validate email entries
    and custom roles at registration time.
    """
    email = forms.EmailField(required=True, help_text="Required. Input a valid email address.")
    first_name = forms.CharField(max_length=30, required=True, help_text="Required.")
    last_name = forms.CharField(max_length=30, required=True, help_text="Required.")
    role = forms.ChoiceField(
        choices=[('editor', 'Editor'), ('viewer', 'Viewer')],
        required=True,
        initial='viewer',
        help_text="Select your target system role (Admin roles can only be granted by existing Administrators)."
    )

    class Meta(UserCreationForm.Meta):
        fields = UserCreationForm.Meta.fields + ('email', 'first_name', 'last_name')

    def clean_email(self) -> str:
        """Enforces global email uniqueness validation."""
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("A user account with this email address already exists.")
        return email


class UserUpdateForm(forms.ModelForm):
    """
    Form to update standard User details.
    """
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']

    def clean_email(self) -> str:
        email = self.cleaned_data.get('email')
        # Check uniqueness but ignore the current user
        if User.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("A user account with this email address already exists.")
        return email


class ProfileUpdateForm(forms.ModelForm):
    """
    Form to update Profile-specific details (bio, role, etc.).
    """
    class Meta:
        model = Profile
        fields = ['role', 'bio']
