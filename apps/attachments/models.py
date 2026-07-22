from django.db import models
from apps.users.models import User
from apps.core.models import BaseModel
from apps.issues.models import Issue
from apps.comments.models import Comment

# Create your models here.

class Attachment(BaseModel):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE,related_name='attachments',null=True,blank=True)
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE,related_name='comments',null=True,blank=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL,related_name='uploaded_by',null=True)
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


