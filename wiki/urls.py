from django.urls import path
from . import views

app_name = 'wiki'

urlpatterns = [
    path('', views.PageListView.as_view(), name='page_list'),
    path('create/', views.page_create, name='page_create'),
    path('search/', views.search, name='search'),
    path('<str:slug>/', views.PageDetailView.as_view(), name='page_detail'),
    path('<str:slug>/edit/', views.page_edit, name='page_edit'),
    path('<str:slug>/history/', views.PageHistoryView.as_view(), name='page_history'),
    path('<str:slug>/history/<int:revision_id>/', views.PageRevisionDetailView.as_view(), name='page_revision'),
]
