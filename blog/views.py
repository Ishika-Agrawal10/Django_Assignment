from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.paginator import Paginator
from django.db.models import Count
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import CreateView, DeleteView, UpdateView

from .forms import CommentForm, PostForm, SignupForm
from .models import Post
from .sample_data import SAMPLE_POSTS


def _sample_post_by_slug(slug):
    for post in SAMPLE_POSTS:
        if post['slug'] == slug:
            return post
    return None


def home(request):
    try:
        posts = list(Post.objects.select_related('author').annotate(comment_total=Count('comments')))
    except Exception:
        posts = []

    paginator = Paginator(posts or SAMPLE_POSTS, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'blog/home.html', {'page_obj': page_obj})


def post_detail(request, slug):
    post = None
    comments = []
    liked = False
    like_count = 0

    try:
        post = get_object_or_404(Post.objects.select_related('author'), slug=slug)
        comments = post.comments.all()
        liked = request.user.is_authenticated and post.likes.filter(pk=request.user.pk).exists()
        like_count = post.like_count
    except Exception:
        sample_post = _sample_post_by_slug(slug)
        if sample_post is None:
            raise Http404('Post not found')
        return render(
            request,
            'blog/detail.html',
            {
                'post': None,
                'sample_post': sample_post,
                'comments': [],
                'comment_form': CommentForm(),
                'liked': False,
                'like_count': 0,
            },
        )

    return render(
        request,
        'blog/detail.html',
        {
            'post': post,
            'sample_post': None,
            'comments': comments,
            'comment_form': CommentForm(),
            'liked': liked,
            'like_count': like_count,
        },
    )


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'Your post was created successfully.')
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'

    def test_func(self):
        return self.get_object().author == self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Your post was updated successfully.')
        return super().form_valid(form)


class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = '/'

    def test_func(self):
        return self.get_object().author == self.request.user


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully.')
            return redirect('home')
    else:
        form = SignupForm()

    return render(request, 'registration/signup.html', {'form': form})


@login_required
def toggle_like(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if post.likes.filter(pk=request.user.pk).exists():
        post.likes.remove(request.user)
        messages.info(request, 'You removed your like.')
    else:
        post.likes.add(request.user)
        messages.success(request, 'You liked this post.')
    return redirect(post.get_absolute_url())


@login_required
def add_comment(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method != 'POST':
        return redirect(post.get_absolute_url())

    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.save()
        messages.success(request, 'Comment posted.')
    return redirect(post.get_absolute_url())
