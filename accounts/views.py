from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib import messages
from .forms import SignUpForm
from .models import User


def signup(request):
    """회원가입"""
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'{user.username}님, 환영합니다!')
            return redirect('wiki:page_list')
    else:
        form = SignUpForm()
    
    return render(request, 'accounts/signup.html', {'form': form})


def profile(request, username):
    """사용자 프로필"""
    user = get_object_or_404(User, username=username)
    
    # 사용자가 작성한 문서 리비전
    revisions = user.pagerevision_set.all()[:10]
    
    # 사용자가 작성한 토론 댓글
    posts = user.post_set.filter(is_deleted=False)[:10]
    
    return render(request, 'accounts/profile.html', {
        'profile_user': user,
        'revisions': revisions,
        'posts': posts
    })

