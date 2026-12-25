from django.db.models.signals import post_save
from django.contrib.auth.models import Group
from django.contrib.auth.models import User

from .models import *
from decimal import Decimal
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import UserAvatar
from .models import UserPin

from .models import Wallets
from .models import Amount


@receiver(post_save, sender=User)
def create_user_amount(sender, instance, created, **kwargs):
    if created:
        Amount.objects.get_or_create(
            user=instance,
            defaults={
                'balance': Decimal('0.00'),
                'status': 'active'
            }
        )

@receiver(post_save, sender=User)
def create_user_wallets(sender, instance, created, **kwargs):
    if created:
        Wallets.objects.get_or_create(user=instance)

@receiver(post_save, sender=User)
def create_user_pin(sender, instance, created, **kwargs):
    if created:
        UserPin.objects.get_or_create(
            user=instance,
            defaults={
                'is_active': False,
                'pin_hash': ''
            }
        )

@receiver(post_save, sender=User)
def create_user_avatar(sender, instance, created, **kwargs):
    if created:
        UserAvatar.objects.get_or_create(user=instance)