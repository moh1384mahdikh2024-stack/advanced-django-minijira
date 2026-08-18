from django.contrib import admin
from .models import Comment,CommentMention,CommentReaction

# Register your models here.
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('issue', 'author', 'created_at', 'updated_at')
@admin.register(CommentMention)
class CommentMentionAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at', 'updated_at')

@admin.register(CommentReaction)
class CommentReactionAdmin(admin.ModelAdmin):
    list_display = ('emoji', 'created_at', 'updated_at')