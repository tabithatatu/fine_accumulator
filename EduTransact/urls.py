from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from fine import views
from django.contrib.auth import views as auth_views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/fines/')),  # redirect root to /fines/
    path('fines/', include('fine.urls')),
    path('accounts/', include('django.contrib.auth.urls')),  # <-- add this
    path('dashboard/', views.dashboard, name='dashboard'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
]
