from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class GeneratedCode(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    input_text = models.TextField()
    html_code = models.TextField()
    css_code = models.TextField()
    js_code = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    title = models.CharField(max_length=200, blank=True)
    
    class Meta:
        ordering = ['-created_at']

class CodeExecution(models.Model):
    generated_code = models.ForeignKey(GeneratedCode, on_delete=models.CASCADE)
    execution_output = models.TextField(blank=True)
    execution_error = models.TextField(blank=True)
    execution_time = models.FloatField(null=True)
    executed_at = models.DateTimeField(auto_now_add=True)
