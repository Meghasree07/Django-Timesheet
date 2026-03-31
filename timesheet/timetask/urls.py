from django.urls import path
from .import views

urlpatterns=[
    path('add/',views.create_entry,name='add_entry'),
    path('', views.list_entries, name='list_entries'),
    path('edit/<int:id>/', views.update_entry, name='update_entry'),
    path('delete/<int:id>/', views.delete_entry, name='delete_entry'),
    path('ajax/load-modules',views.load_modules,name='load_modules'),
    path('ajax/load-tasks/',views.load_tasks,name='load_tasks'),
]