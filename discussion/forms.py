from django import forms
from .models import Thread, Post


class ThreadCreateForm(forms.ModelForm):
    """토론 스레드 생성 폼"""
    first_post = forms.CharField(widget=forms.Textarea, label='첫 댓글')
    
    class Meta:
        model = Thread
        fields = ['title']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].widget.attrs.update({'class': 'form-control', 'placeholder': '토론 제목'})
        self.fields['first_post'].widget.attrs.update({'class': 'form-control', 'rows': 10, 'placeholder': '토론 내용을 입력하세요'})


class PostCreateForm(forms.ModelForm):
    """토론 댓글 작성 폼"""
    class Meta:
        model = Post
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': '댓글을 입력하세요'})
        }
