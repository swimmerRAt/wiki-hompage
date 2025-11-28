from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class SignUpForm(UserCreationForm):
    """회원가입 폼"""
    email = forms.EmailField(max_length=254, required=True, help_text='필수. 유효한 이메일 주소를 입력하세요.')
    nickname = forms.CharField(max_length=50, required=False, help_text='선택. 닉네임을 입력하세요.')
    
    class Meta:
        model = User
        fields = ('username', 'email', 'nickname', 'password1', 'password2')
