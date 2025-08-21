from rest_framework import serializers
from .models import GeneratedCode, CodeExecution

class GeneratedCodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = GeneratedCode
        fields = ['id', 'title', 'input_text', 'html_code', 'css_code', 'js_code', 'created_at']
        read_only_fields = ['id', 'created_at']

class CodeExecutionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CodeExecution
        fields = ['id', 'execution_output', 'execution_error', 'execution_time', 'executed_at']
        read_only_fields = ['id', 'executed_at']
