# apps/news/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import News
from .forms import NewsForm

def news_list(request):
    news_items = News.objects.order_by('-created_at')

    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "News item created successfully!")
            return redirect('news:news_list')
    else:
        form = NewsForm()

    return render(request, 'news/news_list.html', {'news_items': news_items, 'form': form})


def news_detail(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    return render(request, 'news/news_detail.html', {'news_item': news_item})


def news_edit(request, pk):
    news_item = get_object_or_404(News, pk=pk)

    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES, instance=news_item)
        if form.is_valid():
            form.save()
            messages.success(request, "News item updated successfully!")
            return redirect('news:news_list')
    else:
        form = NewsForm(instance=news_item)

    return render(request, 'news/news_edit.html', {'form': form, 'news_item': news_item})


def news_delete(request, pk):
    news_item = get_object_or_404(News, pk=pk)

    if request.method == 'POST':
        news_item.delete()
        messages.success(request, "News item deleted successfully!")
        return redirect('news:news_list')

    return render(request, 'news/news_delete.html', {'news_item': news_item})
