from django import forms
from . models import Issue,Profile,Comment,Project
from django.contrib.auth.models import User


class IssueForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = [
            'title','description','status','assigned_to','screenshot'
        ]

       
    def __init__(self, *args, **kwargs):
        super(IssueForm, self).__init__(*args, **kwargs)
        self.fields['assigned_to'].queryset = User.objects.all()

            


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['body']
        widgets = {
            'body': forms.Textarea(attrs={'rows': 2 , 'placeholder':'Add a comment'})
        }

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            'bio' , 'avatar'
        ]


# Add ProjectForm for creating projects
class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows':3}),
        }
