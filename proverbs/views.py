from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from .models import Proverb, Category
from .forms import SubmissionForm

def home(request):
    latest = Proverb.objects.filter(status="published")
    featured = latest.filter(featured=True).first() or latest.first()
    return render(request, "proverbs/home.html", {"featured": featured, "latest": latest.exclude(pk=getattr(featured, "pk", None))[:8], "categories": Category.objects.all()})

def proverb_list(request):
    items = Proverb.objects.filter(status="published")
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    if query: items = items.filter(Q(text__icontains=query) | Q(category__name__icontains=query))
    if category: items = items.filter(category__slug=category)
    return render(request, "proverbs/list.html", {"proverbs": items, "categories": Category.objects.all(), "query": query, "selected_category": category})

def proverb_detail(request, slug):
    item = get_object_or_404(Proverb, slug=slug, status="published")
    Proverb.objects.filter(pk=item.pk).update(views=item.views + 1)
    item.views += 1
    return render(request, "proverbs/detail.html", {"proverb": item})

def submit_proverb(request):
    form = SubmissionForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your proverb has been submitted for review. Thank you!")
        return redirect("submit")
    return render(request, "proverbs/submit.html", {"form": form})

def about(request):
    return render(request, "proverbs/about.html")
