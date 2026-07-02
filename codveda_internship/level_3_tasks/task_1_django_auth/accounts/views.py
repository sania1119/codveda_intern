from django.contrib import messages
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm


def home(request: HttpRequest) -> HttpResponse:
    """Simple homepage/dashboard redirection router."""
    if request.user.is_authenticated:
        return redirect('profile')
    return render(request, 'home.html')


def register(request: HttpRequest) -> HttpResponse:
    """
    Handles registering new user credentials.
    Generates a secure email verification token and outputs it to the console.
    """
    if request.user.is_authenticated:
        return redirect('profile')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = True  # We keep user active but mark email_verified = False in Profile
            user.save()

            # The post_save signal auto-creates the Profile. We now set the role selected.
            role = form.cleaned_data.get('role')
            user.profile.role = role
            user.profile.save()

            # Send Email Verification Link
            token = default_token_generator.make_token(user)
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            
            # Construct verification link
            domain = request.get_host()
            verify_url = f"http://{domain}/verify/{uid}/{token}/"

            # Render email template
            subject = 'Verify Your Codveda Account'
            message = f"Hello {user.first_name},\n\nPlease click the link below to verify your account:\n{verify_url}\n\nRegards,\nCodveda Admin"
            
            send_mail(
                subject,
                message,
                'admin@codveda.com',
                [user.email],
                fail_silently=False,
            )

            messages.success(
                request,
                "Registration successful! A verification link has been printed to the server console. "
                "Please verify your email address to complete registration."
            )
            return redirect('login')
    else:
        form = UserRegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def verify_email(request: HttpRequest, uidb64: str, token: str) -> HttpResponse:
    """
    Validates the verification link token.
    Updates Profile.email_verified upon success.
    """
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        user.profile.email_verified = True
        user.profile.save()
        messages.success(request, "Your email has been verified successfully! You can now log in.")
        return redirect('login')
    else:
        return render(request, 'accounts/email_verification_failed.html')


@login_required
def profile(request: HttpRequest) -> HttpResponse:
    """
    Renders and processes standard credentials updates
    and custom Profile bios/roles.
    """
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, instance=request.user.profile)

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, "Your profile changes have been updated successfully.")
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'accounts/profile.html', context)
