from django.urls import path
from . import views

urlpatterns = [
    path('generate/', views.generate_code, name='generate_code'),
    path('recent/', views.get_recent_codes, name='get_recent_codes'),
    path('code/<int:code_id>/', views.get_code_detail, name='get_code_detail'),
    path('run/<int:code_id>/', views.run_code, name='run_code'),
    path('preview/<int:code_id>/', views.preview_code, name='preview_code'),
]
