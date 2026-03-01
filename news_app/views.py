from django.shortcuts import render, get_object_or_404
from .models import Category, Post, ADV
from django.db.models import Q
import random


def home_page(request):
    hot_posts = Post.objects.all().order_by('-created_at')[:4]
    posts = Post.objects.all().order_by('-created_at')
    all_advs = list(ADV.objects.all())
    advs = random.sample(all_advs, min(4, len(all_advs)))
    context = {
        'hot_posts': hot_posts,
        'posts': posts,
        'advs': advs,
    }
    return render(request, "index.html", context)


def all_news_page(request):
    posts = Post.objects.all().order_by('-created_at')
    all_advs = list(ADV.objects.all())
    advs = random.sample(all_advs, min(4, len(all_advs)))
    context = {
        'posts': posts,
        'advs': advs,
    }
    return render(request, "all-news.html", context)


def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category=category).order_by('-created_at')
    all_advs = list(ADV.objects.all())
    advs = random.sample(all_advs, min(4, len(all_advs)))
    context = {
        'category': category,
        'posts': posts,
        'advs': advs,
    }
    return render(request, "news-by-category.html", context)


def search_page(request):
    all_advs = list(ADV.objects.all())
    advs = random.sample(all_advs, min(4, len(all_advs)))
    return render(request, "search.html", {'advs': advs})


def search_results(request):
    query = request.GET.get('q')
    results = []
    all_advs = list(ADV.objects.all())
    advs = random.sample(all_advs, min(4, len(all_advs)))
    if query:
        results = Post.objects.filter(
            Q(title__iregex=query) | Q(description__iregex=query)
        )
    context = {
        'query': query,
        'results': results,
        'advs': advs,
    }
    return render(request, "search-results.html", context)


def read_news_page(request, pk):
    post = get_object_or_404(Post, pk=pk)

    # 4 рандом басқа пост
    other_posts = list(Post.objects.exclude(pk=pk))
    if len(other_posts) > 4:
        other_posts = random.sample(other_posts, 4)

    # Рандом жарнамалар
    all_advs = list(ADV.objects.all())
    advs = random.sample(all_advs, min(4, len(all_advs)))

    context = {
        'post': post,
        'other_posts': other_posts,
        'advs': advs,
    }
    return render(request, "read-news.html", context)