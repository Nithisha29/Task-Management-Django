from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_task, name='add_task'),
    path('viewall/', views.viewall, name='viewall'),
    path('update/<int:task_id>/', views.update, name='update'),
    path('delete/<int:task_id>/', views.task_delete, name='delete'), 
    # path('submit/<int:id>', views.submit_task, name='submit_task'),
]