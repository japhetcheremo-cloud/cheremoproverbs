from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    def save(self, *args, **kwargs):
        if not self.slug: self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    def __str__(self): return self.name

class Proverb(models.Model):
    STATUS_CHOICES = [("draft", "Draft"), ("published", "Published")]
    text = models.TextField()
    signature = models.CharField(max_length=80, default="cheremo proverbs")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="proverbs")
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="draft")
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    published_at = models.DateTimeField(null=True, blank=True)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    views = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["-published_at", "-created_at"]
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.text[:55])[:160] or "proverb"
            original, n = self.slug, 2
            while Proverb.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                self.slug = f"{original}-{n}"; n += 1
        super().save(*args, **kwargs)
    def __str__(self): return self.text[:70]

class Submission(models.Model):
    STATUS_CHOICES = [("pending", "Pending review"), ("approved", "Approved"), ("rejected", "Rejected")]
    name = models.CharField(max_length=80)
    email = models.EmailField(blank=True)
    text = models.TextField(max_length=700)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="pending")
    submitted_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.name}: {self.text[:50]}"
