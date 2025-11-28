from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils.text import slugify

User = get_user_model()


class Page(models.Model):
    """위키 문서"""
    title = models.CharField(max_length=255, unique=True, verbose_name='제목')
    slug = models.CharField(max_length=255, unique=True, verbose_name='URL 슬러그', db_index=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='생성일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')
    is_locked = models.BooleanField(default=False, verbose_name='편집 잠금')
    view_count = models.PositiveIntegerField(default=0, verbose_name='조회수')
    
    class Meta:
        verbose_name = '문서'
        verbose_name_plural = '문서 목록'
        ordering = ['-updated_at']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('wiki:page_detail', kwargs={'slug': self.slug})
    
    def get_latest_revision(self):
        return self.revisions.first()
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title, allow_unicode=True)
        super().save(*args, **kwargs)


class PageRevision(models.Model):
    """문서 버전"""
    page = models.ForeignKey(Page, related_name='revisions', on_delete=models.CASCADE, verbose_name='문서')
    content = models.TextField(verbose_name='내용')
    summary = models.CharField(max_length=255, blank=True, verbose_name='편집 요약')
    author = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, verbose_name='작성자')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='생성일')
    is_minor = models.BooleanField(default=False, verbose_name='사소한 편집')
    
    class Meta:
        verbose_name = '문서 버전'
        verbose_name_plural = '문서 버전 목록'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.page.title} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"


class Category(models.Model):
    """문서 분류"""
    name = models.CharField(max_length=100, unique=True, verbose_name='분류명')
    slug = models.CharField(max_length=100, unique=True, verbose_name='URL 슬러그', db_index=True)
    parent = models.ForeignKey(
        'self', 
        null=True, 
        blank=True,
        related_name='children',
        on_delete=models.CASCADE,
        verbose_name='상위 분류'
    )
    description = models.TextField(blank=True, verbose_name='설명')
    
    class Meta:
        verbose_name = '분류'
        verbose_name_plural = '분류 목록'
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)


class PageCategory(models.Model):
    """문서-분류 연결"""
    page = models.ForeignKey(Page, on_delete=models.CASCADE, verbose_name='문서')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='분류')
    added_at = models.DateTimeField(auto_now_add=True, verbose_name='추가일')
    
    class Meta:
        verbose_name = '문서 분류'
        verbose_name_plural = '문서 분류 목록'
        unique_together = ('page', 'category')
    
    def __str__(self):
        return f"{self.page.title} - {self.category.name}"

