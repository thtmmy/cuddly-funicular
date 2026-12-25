from django.contrib import admin

# Register your models here.
from .models import Profile
from django import forms

from .models import Amount


from .models import UserAvatar
# admin.py

from django.contrib import admin
from .models import Withdraw


from django.contrib import admin
from .models import Withdraw
from .models import UserPin
from django.contrib import admin
from .models import Wallets


@admin.register(Wallets)
class WalletsAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'btc',
        'eth',
        'usdt',
        'btch',
        'bnb',
        'sol',
        'doge',
        'xpr',
        'shib',
        'created_at',
    )

    search_fields = (
        'user__username',
        'btc',
        'eth',
        'usdt',
        'btch',
        'bnb',
        'sol',
        'doge',
        'xpr',
        'shib',
    )

    list_filter = ('created_at',)

    readonly_fields = ('created_at', 'updated_at')

    ordering = ('-created_at',)

    fieldsets = (
        ('User Information', {
            'fields': ('user',)
        }),
        ('Cryptocurrency Wallets', {
            'fields': (
                'btc',
                'eth',
                'usdt',
                'btch',
                'bnb',
                'sol',
                'doge',
                'xpr',
                'shib',
            )
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )


class UserPinAdminForm(forms.ModelForm):

    new_pin = forms.CharField(
        required=False,
        max_length=6,
        min_length=6,
        widget=forms.PasswordInput,
        label="New 6-digit PIN"
    )

    class Meta:
        model = UserPin
        fields = ['user', 'is_active']

    def clean_new_pin(self):
        pin = self.cleaned_data.get('new_pin')

        if pin and (not pin.isdigit() or len(pin) != 6):
            raise forms.ValidationError(
                "PIN must contain exactly 6 digits."
            )

        return pin


@admin.register(UserPin)
class UserPinAdmin(admin.ModelAdmin):

    form = UserPinAdminForm

    list_display = (
        'user',
        'is_active',
        'created_at',
        'updated_at',
    )

    list_filter = ('is_active',)
    search_fields = ('user__username', 'user__email')

    def save_model(self, request, obj, form, change):

        new_pin = form.cleaned_data.get('new_pin')

        if new_pin:
            obj.set_pin(new_pin)

        if not obj.pin_hash:
            raise forms.ValidationError(
                "A PIN must be configured before saving."
            )

        super().save_model(request, obj, form, change)

@admin.register(Withdraw)
class WithdrawAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'reference',
        'method',
        'amount',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'method',
        'created_at',
    )

    search_fields = (
        'user__username',
        'reference',
        'destination',
        'bank_name',
        'account_number',
    )

    readonly_fields = (
        'reference',
        'created_at',
        'updated_at',
    )

    list_editable = ('status',)

    ordering = ('-created_at',)


@admin.register(UserAvatar)
class UserAvatarAdmin(admin.ModelAdmin):
    list_display = ('user', 'avatar_preview')
    search_fields = ('user__username', 'user__email')
    list_select_related = ('user',)

    def avatar_preview(self, obj):
        if obj.image:
            return obj.image.url
        return "No image"

    avatar_preview.short_description = "Profile Picture"

@admin.register(Amount)
class AmountAdmin(admin.ModelAdmin):
    list_display = ('user', 'balance', 'status', 'updated_at')
    list_filter = ('status',)
    search_fields = ('user__username', 'user__email')
    list_editable = ('status',)



@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'dial_code',
        'phone',
        'currency',
        'referral_code',
        'terms_accepted',
        'created_at',
    )

    search_fields = (
        'user__username',
        'user__email',
        'phone',
        'referral_code',
    )

    list_filter = ('currency', 'terms_accepted')