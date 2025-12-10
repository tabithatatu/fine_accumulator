from django.urls import path
from . import views
from uuid import UUID

urlpatterns = [
    path('', views.fine_list, name='fine_list'),

    path('create/', views.fine_create, name='fine_create'),
    path('<uuid:pk>', views.fine_detail, name='fine_detail'),
    path('<uuid:pk>/edit/', views.fine_edit, name='fine_edit'),
    path('<uuid:pk>/delete/', views.fine_delete, name='fine_delete'),

]
