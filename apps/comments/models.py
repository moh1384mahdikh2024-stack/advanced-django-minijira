from django.db import models
from apps.core.models import BaseModel
from apps.users.models import User
from apps.issues.models import Issue

# Create your models here.

class Comment(BaseModel):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE,related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE,related_name='comments')
    # parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')
    body = models.TextField()
    # is_internal = models.BooleanField(default=False)
    edited_at = models.DateTimeField(null=True, blank=True)
    mentions = models.ManyToManyField(User, related_name='mentioned_comments',through='CommentMention')
    reactions = models.ManyToManyField(User, related_name='reactions',through='CommentReaction')

    class Meta:
        db_table = 'comments'
        ordering = ['-created_at']
    def __str__(self):
        return f'{self.body[:50]}...'

class CommentReaction(BaseModel):
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE,related_name='reacted_user')
    user = models.ForeignKey(User, on_delete=models.CASCADE,related_name='reactions_reacted')
    emoji = models.CharField(max_length=100)

    class Meta:
        db_table = 'comment_reactions'
        ordering = ['-created_at']
        unique_together = (('comment', 'user'),)
    def __str__(self):
        return f'{self.comment.body[:50]}... | {self.emoji}'



class CommentMention(BaseModel):
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE,related_name='mentioned_users')
    user = models.ForeignKey(User, on_delete=models.CASCADE,related_name='mentioned_in_comments')
    is_read = models.BooleanField(default=False)
    class Meta:
        db_table = 'comment_mentions'
    def __str__(self):
        return f'{self.comment.body[:50]}... | {self.user}'

        
