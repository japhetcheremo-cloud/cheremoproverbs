from django.contrib import admin
from .models import Category, Proverb, Submission

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Proverb)
class ProverbAdmin(admin.ModelAdmin):
    list_display = ("text_preview", "category", "status", "featured", "published_at", "views")
    list_filter = ("status", "category", "featured")
    search_fields = ("text",)
    list_editable = ("status", "featured")
    readonly_fields = ("views",)
    def text_preview(self, obj): return obj.text[:75]

@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ("name", "text_preview", "category", "status", "submitted_at")
    list_filter = ("status", "category")
    search_fields = ("name", "email", "text")
    list_editable = ("status",)
    actions = ["publish_selected"]
    @admin.action(description="Approve selected submissions and create proverbs")
    def publish_selected(self, request, queryset):
        for item in queryset.filter(status="pending"):
            Proverb.objects.create(text=item.text, category=item.category, status="published")
            item.status = "approved"
            item.save(update_fields=["status"])
    def text_preview(self, obj): return obj.text[:65]
