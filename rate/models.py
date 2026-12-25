from django.db import models

# Create your models here.
from decimal import Decimal
from django.contrib.auth.hashers import make_password, check_password

from django.db import models
from django.contrib.auth.models import User
import uuid

def generate_withdrawal_reference():
    return f"WD-{uuid.uuid4().hex[:12].upper()}"


class UserPin(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='security_pin'
    )

    pin_hash = models.CharField(max_length=255, blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def set_pin(self, raw_pin):
        if not raw_pin.isdigit() or len(raw_pin) != 6:
            raise ValueError("PIN must contain exactly 6 digits.")

        self.pin_hash = make_password(raw_pin)

    def check_pin(self, raw_pin):
        return check_password(raw_pin, self.pin_hash)

    def __str__(self):
        return f"{self.user.username} - Security PIN"

class Profile(models.Model):

    CURRENCY_CHOICES = (
        ('USD', 'US Dollar'),
        ('EUR', 'Euro'),
        ('GBP', 'Pound Sterling'),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    dial_code = models.CharField(max_length=10, blank=True)
    phone = models.CharField(max_length=30)
    country = models.CharField(max_length=100)
    currency = models.CharField(
        max_length=3,
        choices=CURRENCY_CHOICES,
        default='USD'
    )

    referral_code = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    terms_accepted = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username

from django.db import models
from django.contrib.auth.models import User
from decimal import Decimal


class Amount(models.Model):

    STATUS_CHOICES = (
        ('active', 'Active'),
        ('frozen', 'Frozen'),
        ('deactivated', 'Deactivated'),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='amount'
    )

    balance = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=Decimal('0.00')
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active'
    )

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.status}"


class UserAvatar(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='avatar'
    )

    image = models.ImageField(
        upload_to='avatars/',
        default='avatars/default.png',
        blank=True
    )

    def __str__(self):
        return f"{self.user.username} Avatar"


# models.py
# models.py

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import uuid

class Withdraw(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Processing', 'Processing'),
        ('Approved', 'Approved'),
        ('Completed', 'Completed'),
        ('Rejected', 'Rejected'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    method = models.CharField(max_length=100)

    amount = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    reference = models.CharField(
        max_length=30,
        unique=True,
        editable=False,
        default=generate_withdrawal_reference
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    wallet_address = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    bank = models.CharField(max_length=255, blank=True, null=True)
    accno = models.CharField(max_length=100, blank=True, null=True)
    accname = models.CharField(max_length=255, blank=True, null=True)
    routing = models.CharField(max_length=100, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.reference}"


class Wallets(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='wallets'
    )

    btc = models.CharField(max_length=255, default='Generating...')
    eth = models.CharField(max_length=255, default='Generating...')
    usdt = models.CharField(max_length=255, default='Generating...')
    btch = models.CharField(max_length=255, default='Generating...')
    bnb = models.CharField(max_length=255, default='Generating...')
    sol = models.CharField(max_length=255, default='Generating...')
    doge = models.CharField(max_length=255, default='Generating...')
    xpr = models.CharField(max_length=255, default='Generating...')
    shib = models.CharField(max_length=255, default='Generating...')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.user.username} Wallets'