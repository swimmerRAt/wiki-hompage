from django.urls import path
from . import views

app_name = 'discussion'

urlpatterns = [
    path('<str:page_slug>/', views.thread_list, name='thread_list'),
    path('<str:page_slug>/create/', views.thread_create, name='thread_create'),
    path('thread/<int:thread_id>/', views.thread_detail, name='thread_detail'),
    path('thread/<int:thread_id>/post/', views.post_create, name='post_create'),
]
