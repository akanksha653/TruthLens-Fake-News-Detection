
from django.urls import path
from . import views

urlpatterns = [

    # Home
    path('', views.home, name='home'),

   
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # User profile
    path('profile/', views.profile, name='profile'),

    # Prediction history
    path('history/', views.history, name='history'),

    # Individual history details
    path(
        'history/<uuid:prediction_id>/',
        views.history_detail,
        name='history_detail'
    ),

    # Delete individual history
    path(
        'history/delete/<uuid:prediction_id>/',
        views.delete_history,
        name='delete_history'
    ),

    # Clear all history
    path(
        'history/clear/',
        views.clear_history,
        name='clear_history'
    ),
]
