from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import DetailView, ListView
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Page, PageRevision, Category
from .forms import PageCreateForm, PageEditForm
from common.utils import render_wiki_content


class PageListView(ListView):
    """문서 목록"""
    model = Page
    template_name = 'wiki/page_list.html'
    context_object_name = 'pages'
    paginate_by = 20


class PageDetailView(DetailView):
    """문서 상세 보기"""
    model = Page
    template_name = 'wiki/page_detail.html'
    context_object_name = 'page'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        page = self.object
        
        # 조회수 증가
        page.view_count += 1
        page.save(update_fields=['view_count'])
        
        # 최신 리비전 가져오기
        latest_revision = page.get_latest_revision()
        if latest_revision:
            context['latest_revision'] = latest_revision
            context['rendered_content'] = render_wiki_content(latest_revision.content)
        else:
            context['rendered_content'] = '<p>내용이 없습니다.</p>'
        
        # 토론 스레드 개수
        context['thread_count'] = page.threads.count()
        
        return context


class PageHistoryView(ListView):
    """문서 히스토리"""
    template_name = 'wiki/page_history.html'
    context_object_name = 'revisions'
    paginate_by = 50
    
    def get_queryset(self):
        self.page = get_object_or_404(Page, slug=self.kwargs['slug'])
        return self.page.revisions.all()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page'] = self.page
        return context


class PageRevisionDetailView(DetailView):
    """특정 리비전 상세"""
    model = PageRevision
    template_name = 'wiki/page_revision_detail.html'
    context_object_name = 'revision'
    pk_url_kwarg = 'revision_id'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page'] = self.object.page
        context['rendered_content'] = render_wiki_content(self.object.content)
        return context


@login_required
def page_create(request):
    """문서 생성"""
    if request.method == 'POST':
        form = PageCreateForm(request.POST)
        if form.is_valid():
            page = form.save()
            # 첫 리비전 생성
            PageRevision.objects.create(
                page=page,
                content=form.cleaned_data['content'],
                summary=form.cleaned_data.get('summary', '문서 생성'),
                author=request.user
            )
            messages.success(request, f'문서 "{page.title}"가 생성되었습니다.')
            return redirect('wiki:page_detail', slug=page.slug)
    else:
        form = PageCreateForm()
    
    return render(request, 'wiki/page_create.html', {'form': form})


@login_required
def page_edit(request, slug):
    """문서 편집"""
    page = get_object_or_404(Page, slug=slug)
    
    # 잠금 체크
    if page.is_locked and not request.user.has_perm('wiki.change_page'):
        messages.error(request, '이 문서는 편집이 잠겨있습니다.')
        return redirect('wiki:page_detail', slug=page.slug)
    
    latest = page.get_latest_revision()
    
    if request.method == 'POST':
        form = PageEditForm(request.POST)
        if form.is_valid():
            PageRevision.objects.create(
                page=page,
                content=form.cleaned_data['content'],
                summary=form.cleaned_data.get('summary', ''),
                author=request.user,
                is_minor=form.cleaned_data.get('is_minor', False)
            )
            messages.success(request, f'문서가 수정되었습니다.')
            return redirect('wiki:page_detail', slug=page.slug)
    else:
        initial_data = {
            'content': latest.content if latest else '',
        }
        form = PageEditForm(initial=initial_data)
    
    return render(request, 'wiki/page_edit.html', {
        'page': page,
        'form': form,
        'latest_revision': latest
    })


def search(request):
    """문서 검색"""
    query = request.GET.get('q', '')
    results = []
    
    if query:
        # 제목 또는 내용에서 검색
        results = Page.objects.filter(
            Q(title__icontains=query) |
            Q(revisions__content__icontains=query)
        ).distinct()[:50]
    
    return render(request, 'wiki/search.html', {
        'query': query,
        'results': results
    })

