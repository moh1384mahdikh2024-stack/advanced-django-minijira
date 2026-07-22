from django.db import models
from apps.core.models import BaseModel
from apps.users.models import User
from apps.issues.models import Issue

# Create your models here.

class Comment(BaseModel):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE,related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE,related_name='comments')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')
    content = models.TextField()
    is_internal = models.BooleanField(default=False)
    is_edited = models.BooleanField(default=False)

    class Meta:
        db_table = 'comments'
        ordering = ['-created_at']
    def __str__(self):
        return f'{self.content[:50]}...'

class CommentReaction(BaseModel):
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE,related_name='reactions')
    user = models.ForeignKey(User, on_delete=models.CASCADE,related_name='reactions')
    emoji = models.CharField(max_length=100)

    class Meta:
        db_table = 'comment_reactions'
        ordering = ['-created_at']
        unique_together = (('comment', 'user'),)
        
