import subprocess
import tempfile
import os
import time
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from code_generator.models import GeneratedCode, CodeExecution

@api_view(['POST'])
def run_code(request, code_id):
    try:
        code_instance = GeneratedCode.objects.get(id=code_id, user=request.user)
        
        # Create temporary files
        with tempfile.TemporaryDirectory() as temp_dir:
            html_file = os.path.join(temp_dir, 'index.html')
            css_file = os.path.join(temp_dir, 'style.css')
            js_file = os.path.join(temp_dir, 'script.js')
            
            # Write code to files
            with open(html_file, 'w') as f:
                f.write(code_instance.html_code)
            with open(css_file, 'w') as f:
                f.write(code_instance.css_code)
            with open(js_file, 'w') as f:
                f.write(code_instance.js_code)
            
            # For this example, we'll just return the file paths
            # In a real implementation, you might use a headless browser or serve the files
            execution_output = f"Code files created successfully:\n- HTML: {html_file}\n- CSS: {css_file}\n- JS: {js_file}"
            
            # Save execution record
            execution = CodeExecution.objects.create(
                generated_code=code_instance,
                execution_output=execution_output,
                execution_time=0.1
            )
            
            return Response({
                'execution_id': execution.id,
                'output': execution_output,
                'html_preview_url': f'/api/preview/{code_id}/',
                'status': 'success'
            })
            
    except GeneratedCode.DoesNotExist:
        return Response({'error': 'Code not found'}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
def preview_code(request, code_id):
    try:
        code_instance = GeneratedCode.objects.get(id=code_id, user=request.user)
        
        # Combine HTML with inline CSS and JS for preview
        preview_html = code_instance.html_code.replace(
            '<link rel="stylesheet" href="style.css">',
            f'<style>{code_instance.css_code}</style>'
        ).replace(
            '<script src="script.js"></script>',
            f'<script>{code_instance.js_code}</script>'
        )
        
        return Response({
            'html': preview_html,
            'title': code_instance.title
        })
        
    except GeneratedCode.DoesNotExist:
        return Response({'error': 'Code not found'}, status=status.HTTP_404_NOT_FOUND)
