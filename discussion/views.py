from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from wiki.models import Page
from .models import Thread, Post
from .forms import ThreadCreateForm, PostCreateForm


def thread_list(request, page_slug):
    """문서별 토론 스레드 목록"""
    page = get_object_or_404(Page, slug=page_slug)
    threads = page.threads.all()
    
    return render(request, 'discussion/thread_list.html', {
        'page': page,
        'threads': threads
    })


@login_required
def thread_create(request, page_slug):
    """토론 스레드 생성"""
    page = get_object_or_404(Page, slug=page_slug)
    
    if request.method == 'POST':
        form = ThreadCreateForm(request.POST)
        if form.is_valid():
            thread = form.save(commit=False)
            thread.page = page
            thread.created_by = request.user
            thread.save()
            
            # 첫 댓글 생성
            Post.objects.create(
                thread=thread,
                author=request.user,
                content=form.cleaned_data['first_post']
            )
            
            messages.success(request, '토론 스레드가 생성되었습니다.')
            return redirect('discussion:thread_detail', thread_id=thread.id)
    else:
        form = ThreadCreateForm()
    
    return render(request, 'discussion/thread_create.html', {
        'page': page,
        'form': form
    })


def thread_detail(request, thread_id):
    """토론 스레드 상세"""
    thread = get_object_or_404(Thread, id=thread_id)
    posts = thread.posts.filter(is_deleted=False)
    
    # 댓글 작성 폼
    form = PostCreateForm() if request.user.is_authenticated else None
    
    return render(request, 'discussion/thread_detail.html', {
        'thread': thread,
        'page': thread.page,
        'posts': posts,
        'form': form
    })


@login_required
def post_create(request, thread_id):
    """토론 댓글 작성"""
    thread = get_object_or_404(Thread, id=thread_id)
    
    if thread.is_closed:
        messages.error(request, '이 토론은 종료되었습니다.')
        return redirect('discussion:thread_detail', thread_id=thread.id)
    
    if request.method == 'POST':
        form = PostCreateForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.thread = thread
            post.author = request.user
            post.save()
            
            messages.success(request, '댓글이 작성되었습니다.')
            return redirect('discussion:thread_detail', thread_id=thread.id)
    
    return redirect('discussion:thread_detail', thread_id=thread.id)

