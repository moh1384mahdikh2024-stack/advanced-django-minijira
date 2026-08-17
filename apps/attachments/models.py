from django.core.exceptions import ValidationError
from django.db import models
from apps.users.models import User
from apps.core.models import BaseModel
from apps.issues.models import Issue
from apps.comments.models import Comment

# Create your models here.

class Attachment(BaseModel):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE,related_name='attachments')
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE,related_name='attachments',null=True,blank=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL,related_name='attachments',null=True)
    file = models.FileField(upload_to='attachments/')
    file_name = models.CharField(max_length=255)
    size = models.BigIntegerField()
    mime_type = models.CharField(max_length=100)
    checksum = models.CharField(max_length=100,db_index=True)

    class Meta:
        db_table = 'attachments'
        ordering = ['-created_at']
    def __str__(self):
        return self.file_name

    def clean(self):
        if not self.comment is None and not self.comment.issue == self.issue:
            raise ValidationError('This comment does not belong to this issue.')



