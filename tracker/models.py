from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Project(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return self.name
    

class Issue(models.Model):
    STATUS_CHOICES = [
        ('open','Open'),
        ('in_progress','In Progress'),
        ('resolved','Resolved'),
        ('closed','Closed'),
    ]

    project = models.ForeignKey(Project,on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES,default='open')
    assigned_to = models.ForeignKey(User,on_delete=models.SET_NULL,blank=True,null=True , related_name='assigned_issues')
    screenshot = models.ImageField(upload_to='screenshots/',blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User , on_delete=models.CASCADE,related_name='created_issues',null=True,)
    def __str__(self):
        return self.title


class Comment(models.Model):
    issue = models.ForeignKey('Issue',on_delete=models.CASCADE,related_name='comments')
    author = models.ForeignKey(User,on_delete=models.CASCADE)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.author.username} on {self.issue.title}"
    

class Profile(models.Model):
    user = models.OneToOneField(User , on_delete=models.CASCADE)
    bio = models.TextField(null=True,blank=True)
    avatar = models.ImageField(upload_to='avatar/', blank=True,null=True)

    def __str__(self):
        return self.user.username
