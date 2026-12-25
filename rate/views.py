from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.db import transaction, IntegrityError
from django.views.decorators.http import require_POST
from django.db.models import Sum
from .models import Profile
from django.views.decorators.http import require_http_methods
from django.contrib.auth import update_session_auth_hash
from .models import Profile, UserAvatar
# ==========================================
# REGISTRATION VIEW
# ==========================================
from django.core.paginator import Paginator

from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone

from .models import UserPin, Withdraw





@login_required(login_url='login')
def pin(request, withdrawal_id):

    # Get the exact withdrawal belonging to this user
    withdrawal = get_object_or_404(
        Withdraw,
        id=withdrawal_id,
        user=request.user,
        status='Pending'
    )

    # Automatically retrieve or create the user's PIN record
    user_pin, created = UserPin.objects.get_or_create(
        user=request.user,
        defaults={
            'is_active': False,
            'pin_hash': ''
        }
    )

    # Require PIN setup if the user has not configured one
    if not user_pin.is_active or not user_pin.pin_hash:
        return redirect('set_pin', withdrawal_id=withdrawal.id)

    if request.method == 'POST':

        entered_pin = request.POST.get('pin', '').strip()

        if not user_pin.check_pin(entered_pin):
            messages.error(request, 'Incorrect PIN. Please try again.')
            return redirect('pin', withdrawal_id=withdrawal.id)

        # Update withdrawal status
        withdrawal.status = 'Processing'
        withdrawal.save(update_fields=['status', 'updated_at'])

        # Go to processing page
        return redirect('withdraw_processing')

    return render(request, 'rate/pin.html', {
        'withdrawal': withdrawal
    })


@require_http_methods(["GET", "POST"])
def register(request):

    # Redirect logged-in users
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        # Get registration details
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        username = request.POST.get('username', '').strip()

        dial_code = request.POST.get('dialCode', '').strip()
        phone = request.POST.get('phone', '').strip()
        currency = request.POST.get('currency', 'USD').strip()

        password = request.POST.get('password', '')
        cpassword = request.POST.get('cpassword', '')

        has_referral = request.POST.get('has_referral')
        referral_code = request.POST.get('ref', '').strip()

        agree_conditions = request.POST.get('agreeConditions')

        # Required field validation
        if not all([
            first_name,
            last_name,
            email,
            username,
            phone,
            password,
            cpassword
        ]):
            messages.error(request, 'Please fill in all required fields.')
            return redirect('register')

        # Email validation
        if '@' not in email or '.' not in email.split('@')[-1]:
            messages.error(request, 'Please enter a valid email address.')
            return redirect('register')

        # Check duplicate email
        if User.objects.filter(email__iexact=email).exists():
            messages.error(request, 'This email address is already registered.')
            return redirect('register')

        # Check duplicate username
        if User.objects.filter(username__iexact=username).exists():
            messages.error(request, 'This username is already taken.')
            return redirect('register')

        # Password confirmation
        if password != cpassword:
            messages.error(request, 'Your passwords do not match.')
            return redirect('register')

        # Accept any non-empty password
        # No uppercase, lowercase, number or special character requirement
        if not password.strip():
            messages.error(request, 'Please enter a password.')
            return redirect('register')

        # Validate currency
        allowed_currencies = ['USD', 'EUR', 'GBP']

        if currency not in allowed_currencies:
            messages.error(request, 'Please select a valid currency.')
            return redirect('register')

        # Terms and conditions
        if agree_conditions != 'yes':
            messages.error(
                request,
                'You must agree to the terms and conditions.'
            )
            return redirect('register')

        # Referral code is optional
        if not has_referral:
            referral_code = ''

        try:
            with transaction.atomic():

                # Create user account
                user = User.objects.create_user(
                    username=username,
                    first_name=first_name,
                    last_name=last_name,
                    email=email,
                    password=password
                )

                # Create user profile
                Profile.objects.create(
                    user=user,
                    dial_code=dial_code,
                    phone=phone,
                    currency=currency,
                    referral_code=referral_code,
                    terms_accepted=True
                )

                # Log in user automatically
                login(request, user)

                messages.success(
                    request,
                    'Your account has been created successfully.'
                )

                return redirect('dashboard')

        except IntegrityError:
            messages.error(
                request,
                'An account with these details already exists. Please try again.'
            )
            return redirect('register')

    return render(request, 'rate/register.html')
# ==========================================
# LOGIN VIEW
# ==========================================

@login_required(login_url='login')
def withdraw_processing(request):

    withdrawal = Withdraw.objects.filter(
        user=request.user,
        status='Processing'
    ).order_by('-created_at').first()

    if not withdrawal:
        messages.error(request, 'No processing withdrawal found.')
        return redirect('dashboard')

    return render(request, 'rate/processing.html', {
        'withdrawal': withdrawal,
    })

def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        username_or_email = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not username_or_email or not password:
            messages.error(request, 'Please enter your login details.')
            return render(request, 'rate/login.html')

        user = User.objects.filter(
            email__iexact=username_or_email
        ).first()

        if user is None:
            user = User.objects.filter(
                username__iexact=username_or_email
            ).first()

        if user:
            authenticated_user = authenticate(
                request,
                username=user.username,
                password=password
            )

            if authenticated_user is not None:

                login(request, authenticated_user)

                messages.success(request, 'Welcome back!')

                return redirect('dashboard')

        messages.error(request, 'Invalid username/email or password.')

    return render(request, 'rate/login.html')


# ==========================================
# LOGOUT VIEW
# ==========================================

@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, "You have logged out successfully.")
    return redirect('login')

# ==========================================
# DASHBOARD VIEW
# ==========================================

# Create your views here.

def index(request):
    context = {}
    return render (request, "rate/index.html", context)


@login_required(login_url='login')
def account(request):

    transactions = Withdraw.objects.filter(
        user=request.user
    ).order_by('-id')

    total_withdrawals = transactions.filter(
        status='Completed'
    ).aggregate(
        total=Sum('amount')
    )['total'] or Decimal('0.00')

    paginator = Paginator(transactions, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'transactions': page_obj,
        'page_obj': page_obj,
        'total_withdrawals': total_withdrawals,
    }
    return render(request, 'rate/account.html', context)


@login_required(login_url='login')
def bot(request):
    context = {}
    return render(request, "rate/bot.html", context)


def contact(request):
    context = {}
    return render(request, "rate/contact.html", context)


@login_required(login_url='login')
def copytrade(request):
    context = {}
    return render(request, "rate/copytrade.html", context)



@login_required(login_url='login')
def dashboard(request):
    context = {}
    return render(request, "rate/dashboard.html", context)



@login_required(login_url='login')
def deposit(request):
    context = {}
    return render(request, "rate/deposit.html", context)


def forget(request):
    context = {}
    return render(request, "rate/forget.html", context)



@login_required(login_url='login')
def market(request):
    context = {}
    return render(request, "rate/market.html", context)


def privacy(request):
    context = {}
    return render(request, "rate/privacy.html", context)



@login_required(login_url='login')
def referrals(request):
    context = {}
    return render(request, "rate/referrals.html", context)



@login_required(login_url='login')
def settings(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user,
        defaults={'phone': ''}
    )

    avatar, created = UserAvatar.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        form_type = request.POST.get('form_type')

        # UPDATE AVATAR
        if form_type == 'avatar':

            image = request.FILES.get('profile')

            if not image:
                messages.error(request, 'Please select a profile picture.')

            elif image.size > 2 * 1024 * 1024:
                messages.error(request, 'Image must not exceed 2MB.')

            else:
                try:
                    from PIL import Image

                    img = Image.open(image)
                    img.verify()

                    image.seek(0)

                    avatar.image = image
                    avatar.save()

                    messages.success(
                        request,
                        'Profile picture updated successfully.'
                    )

                except Exception:
                    messages.error(
                        request,
                        'Please upload a valid image file.'
                    )

            return redirect('settings')

        # UPDATE PERSONAL INFORMATION
        elif form_type == 'personal':

            first_name = request.POST.get('firstname', '').strip()
            last_name = request.POST.get('lastname', '').strip()
            email = request.POST.get('email', '').strip()
            phone = request.POST.get('phone', '').strip()
            dial_code = request.POST.get('dial_code', '').strip()
            country_currency = request.POST.get('currency', 'USD')
            referral_code = request.POST.get('referral_code', '').strip()

            if not first_name or not last_name:
                messages.error(request, 'First name and last name are required.')

            elif not email:
                messages.error(request, 'Email address is required.')

            else:
                try:
                    validate_email(email)

                    if (
                        request.user.__class__.objects
                        .exclude(pk=request.user.pk)
                        .filter(email__iexact=email)
                        .exists()
                    ):
                        messages.error(request, 'This email is already in use.')
                        return redirect('settings')

                    request.user.first_name = first_name
                    request.user.last_name = last_name
                    request.user.email = email
                    request.user.save()

                    profile.phone = phone
                    profile.dial_code = dial_code
                    profile.currency = country_currency
                    profile.referral_code = referral_code
                    profile.save()

                    messages.success(
                        request,
                        'Profile information updated successfully.'
                    )

                except ValidationError:
                    messages.error(request, 'Please enter a valid email address.')

            return redirect('settings')

    context = {
        'profile': profile,
        'avatar': avatar,
    }

    return render(request, 'rate/settings.html', context)




from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash


@login_required(login_url='login')
def settings_security(request):

    if request.method == 'POST':

        current_password = request.POST.get('current', '')
        new_password = request.POST.get('pass', '')

        if not current_password or not new_password:
            messages.error(request, 'Please fill in all password fields.')

        elif not request.user.check_password(current_password):
            messages.error(request, 'Your current password is incorrect.')

        elif len(new_password) < 8:
            messages.error(
                request,
                'Your new password must contain at least 8 characters.'
            )

        elif current_password == new_password:
            messages.error(
                request,
                'Your new password must be different from your current password.'
            )

        else:
            request.user.set_password(new_password)
            request.user.save()

            update_session_auth_hash(request, request.user)

            messages.success(
                request,
                'Your password has been changed successfully.'
            )

        return redirect('settings-security')

    return render(request, 'rate/settings-security.html')



@login_required(login_url='login')
def settings_wallets(request):
    context = {}
    return render(request, "rate/settings-wallets.html", context)



@login_required(login_url='login')
def signal(request):
    context = {}
    return render(request, "rate/signal.html", context)


def terms(request):
    context = {}
    return render(request, "rate/terms.html", context)


from decimal import Decimal, InvalidOperation
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.urls import reverse

from .models import Withdraw
from decimal import Decimal, InvalidOperation
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import render, redirect
from .models import Withdraw


@login_required(login_url='login')
def withdraw(request):

    if request.method == 'GET':
        return render(request, 'rate/withdraw.html')

    method = request.POST.get('method', '').strip()
    amount_value = request.POST.get('amount', '').strip()

    fields = {
        'Bitcoin': 'btc',
        'Ethereum': 'eth',
        'Bitcoin Cash': 'bch',
        'Binance Coin': 'bnb',
        'Solana': 'sol',
        'Hedera': 'hbar',
        'Dogecoin': 'doge',
        'Bonk': 'bonk',
        'Ripple': 'xrp',
        'Shiba Inu': 'shib',
        'Cash App': 'cash',
    }

    if method not in fields and method != 'Bank Transfer' and not method.startswith('USDT ('):
        messages.error(request, 'Invalid withdrawal method.')
        return redirect('withdraw')

    try:
        amount = Decimal(amount_value)

        if not amount.is_finite() or amount < Decimal('1000'):
            messages.error(request, 'Minimum withdrawal amount is 1000.')
            return redirect('withdraw')

    except (InvalidOperation, ValueError):
        messages.error(request, 'Enter a valid withdrawal amount.')
        return redirect('withdraw')

    wallet_address = ''
    bank = ''
    accno = ''
    accname = ''
    routing = ''

    if method == 'Bank Transfer':

        bank = request.POST.get('bank', '').strip()
        accno = request.POST.get('accno', '').strip()
        accname = request.POST.get('accname', '').strip()
        routing = request.POST.get('routing', '').strip()

        if not all([bank, accno, accname, routing]):
            messages.error(request, 'Please complete all bank details.')
            return redirect('withdraw')

    else:
        field = 'usdt' if method.startswith('USDT (') else fields[method]
        wallet_address = request.POST.get(field, '').strip()

        if not wallet_address:
            messages.error(request, 'Enter your destination address.')
            return redirect('withdraw')

    try:
        with transaction.atomic():
            withdrawal = Withdraw.objects.create(
                user=request.user,
                method=method,
                amount=amount,
                wallet_address=wallet_address or None,
                bank=bank or None,
                accno=accno or None,
                accname=accname or None,
                routing=routing or None,
                status='Pending'
            )

        return redirect('pin', withdrawal_id=withdrawal.pk)

    except Exception as e:
        import logging
        logging.exception('Withdrawal creation failed')
        messages.error(request, f'Withdrawal save error: {e}')
        return redirect('withdraw')
