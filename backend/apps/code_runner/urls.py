from django.urls import path
from . import views

urlpatterns = [
    path('run/<int:code_id>/', views.run_code, name='run_code'),
    path('preview/<int:code_id>/', views.preview_code, name='preview_code'),
]
