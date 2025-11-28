from django import forms
from .models import Page, PageRevision


class PageCreateForm(forms.ModelForm):
    """문서 생성 폼"""
    content = forms.CharField(widget=forms.Textarea, label='내용')
    summary = forms.CharField(max_length=255, required=False, label='편집 요약')
    
    class Meta:
        model = Page
        fields = ['title']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].widget.attrs.update({'class': 'form-control', 'placeholder': '문서 제목'})
        self.fields['content'].widget.attrs.update({'class': 'form-control', 'rows': 20, 'placeholder': '마크다운 형식으로 작성하세요'})
        self.fields['summary'].widget.attrs.update({'class': 'form-control', 'placeholder': '어떤 내용을 추가/수정했나요?'})


class PageEditForm(forms.Form):
    """문서 편집 폼"""
    content = forms.CharField(widget=forms.Textarea, label='내용')
    summary = forms.CharField(max_length=255, required=False, label='편집 요약')
    is_minor = forms.BooleanField(required=False, label='사소한 편집')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['content'].widget.attrs.update({'class': 'form-control', 'rows': 20})
        self.fields['summary'].widget.attrs.update({'class': 'form-control', 'placeholder': '무엇을 수정했나요?'})
        self.fields['is_minor'].widget.attrs.update({'class': 'form-check-input'})
