from django.db import models
from django.contrib.auth import get_user_model
from wiki.models import Page

User = get_user_model()


class Thread(models.Model):
    """토론 스레드 - 문서별 토론"""
    page = models.ForeignKey(Page, related_name='threads', on_delete=models.CASCADE, verbose_name='문서')
    title = models.CharField(max_length=255, verbose_name='제목')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='작성자')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='생성일')
    is_closed = models.BooleanField(default=False, verbose_name='종료 여부')
    is_pinned = models.BooleanField(default=False, verbose_name='고정 여부')
    
    class Meta:
        verbose_name = '토론 스레드'
        verbose_name_plural = '토론 스레드 목록'
        ordering = ['-is_pinned', '-created_at']
    
    def __str__(self):
        return f"{self.page.title} - {self.title}"
    
    def post_count(self):
        return self.posts.count()


class Post(models.Model):
    """토론 댓글"""
    thread = models.ForeignKey(Thread, related_name='posts', on_delete=models.CASCADE, verbose_name='스레드')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='작성자')
    content = models.TextField(verbose_name='내용')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='작성일')
    edited_at = models.DateTimeField(auto_now=True, verbose_name='수정일')
    is_deleted = models.BooleanField(default=False, verbose_name='삭제 여부')
    
    class Meta:
        verbose_name = '토론 댓글'
        verbose_name_plural = '토론 댓글 목록'
        ordering = ['created_at']
    
    def __str__(self):
        if self.is_deleted:
            return f"[삭제된 댓글]"
        return f"{self.thread.title} - {self.author} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"

