from django.urls import path
from . import views

urlpatterns = [
    path("", views.project_list, name='project_list'),
    path("project/create/", views.project_create, name='project_create'),
    path("project/<int:project_id>/", views.project_details, name='project_details'),
    path("register/",views.register,name='register'),
    path('project/<int:project_id>/create_issue/',views.create_issue,name="create_issue"),
    path('issue/<int:issue_id>/update_status/',views.update_issue_status,name="update_issue_status"),
    path('update_profile/',views.update_profile,name="update_profile"),
    path('profile/',views.profile_view,name="profile"),
    path('comment/edit/<int:comment_id>/', views.edit_comment, name="edit_comment"),
    path("comment/delete/<int:comment_id>/", views.delete_comment, name="delete_comment"),
    path("dashboard/",views.user_dashboard,name='user_dashboard'),

]
