from django.urls import path
from django.contrib.auth import views as auth_views
from . import views


urlpatterns = [
    path ('', views.index, name = "index"),

    # Authentication
    path('register/', views.register, name='register'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),
    path('forget/', views.forget, name='forget'),

    # Main Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Account
    path('account/', views.account, name='account'),
    path('settings/', views.settings, name='settings'),

    # Trading
    path('market/', views.market, name='market'),
    path('signal/', views.signal, name='signal'),
    path('bot/', views.bot, name='bot'),
    path('copytrade/', views.copytrade, name='copytrade'),

    # Wallet
    path('deposit/', views.deposit, name='deposit'),
    path('withdraw/', views.withdraw, name='withdraw'),
    path('settings-wallets/', views.settings_wallets, name='settings-wallets'),

    # Security
    path('settings-security/', views.settings_security, name='settings-security'),

    # Referrals
    path('referrals/', views.referrals, name='referrals'),

    # Contact
    path('contact/', views.contact, name='contact'),

    # Legal Pages
    path('privacy/', views.privacy, name='privacy'),
    path('terms/', views.terms, name='terms'),
    path('pin/<int:withdrawal_id>/', views.pin, name='pin'),
    path(
    'withdraw-processing/',
    views.withdraw_processing,
    name='withdraw_processing'
),
]