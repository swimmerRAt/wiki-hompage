from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """커스텀 유저 모델 - 나무위키/SCP 위키 스타일"""
    nickname = models.CharField(max_length=50, blank=True, verbose_name='닉네임')
    bio = models.TextField(blank=True, verbose_name='자기소개')
    is_banned = models.BooleanField(default=False, verbose_name='차단 여부')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='가입일')
    
    class Meta:
        verbose_name = '사용자'
        verbose_name_plural = '사용자 목록'
    
    def __str__(self):
        return self.nickname or self.username

