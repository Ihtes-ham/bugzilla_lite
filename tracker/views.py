from django.shortcuts import render,redirect,get_object_or_404
from . models import Project,Issue,Comment
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from . forms import IssueForm , CommentForm , ProfileForm, ProjectForm
from django . http import HttpResponse
from django.db . models import Q
from django.core.paginator import Paginator

# Create your views here.
@login_required
def project_list(request):
    projects = Project.objects.all()
    return render(request,'project_list.html',{"projects":projects})

@login_required
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save()
            return redirect('project_details', project_id=project.id)
    else:
        form = ProjectForm()
    return render(request, 'project_create.html', {'form': form})


def project_details(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    issues_list = Issue.objects.filter(project=project).order_by('-created_at')

    
    paginator = Paginator(issues_list, 5)
    page_number = request.GET.get('page')
    issues = paginator.get_page(page_number)

    form = CommentForm()

    if request.method == "POST":
        issue_id = request.POST.get('issue_id')
        issue = get_object_or_404(Issue, id=issue_id)
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.issue = issue
            comment.author = request.user
            comment.save()
            return redirect("project_details", project_id=project.id)

    return render(request, 'project_detail.html', {
        "project": project,
        "issues": issues,
        "form": form,
    })

    
 

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
        return render(request,'register.html',{"form":form})




def create_issue(request,project_id):
    project = get_object_or_404(Project,id=project_id)
    if request.method == 'POST':
        form = IssueForm(request.POST,request.FILES)
        if form.is_valid():
            issue = form.save(commit=False)
            issue.project = project
            issue.save()
            return redirect('project_details',project_id= project.id)
    else:
        form = IssueForm()
    return render(request,'issue.html',{"form":form , "project":project})
    


@login_required
def update_issue_status(request,issue_id):
    issue = get_object_or_404(Issue,id=issue_id)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Issue.STATUS_CHOICES):
            issue.status = new_status
            issue.save()
    return redirect('project_details',project_id=issue.project.id)


@login_required
def update_profile(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('project_list')  
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'update_profile.html', {"form": form})

@login_required
def profile_view(request):
    profile = request.user.profile
    return render(request,'profile.html',{"profile":profile})


@login_required
def edit_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)

    if comment.author != request.user:
        return redirect("project_details", project_id=comment.issue.project.id)  

    if request.method == 'POST':
        form = CommentForm(request.POST, instance=comment)
        if form.is_valid():
            form.save()
            return redirect("project_details", project_id=comment.issue.project.id)
    else:
        form = CommentForm(instance=comment)

    return render(request, 'edit_comment.html', {
        "form": form,
        "project": comment.issue.project 
    })

    


@login_required
def delete_comment(request,comment_id):
    comment = get_object_or_404(Comment, id=comment_id)

    if comment.author == request.user:
        comment.delete()
    return redirect("project_details",project_id=comment.issue.project.id)

@login_required
def user_dashboard(request):
    user = request.user

    reported_issues = Issue.objects.filter(created_by=request.user)

    comments = Comment.objects.filter(author= request.user)

    return render(
        request , 'user_dashboard.html' , {
            "reported_issues":reported_issues,
            "comments": comments,
        }
    )