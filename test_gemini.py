import sys, os
sys.path.insert(0,'backend')
os.environ['DJANGO_SETTINGS_MODULE']='backend_project.settings'
import django; django.setup()
from core.generator import generate_project_code
from types import SimpleNamespace

p = SimpleNamespace(
    project_name='FitLife Gym',
    prompt='A modern gym and fitness center website with membership plans and class booking',
    pages=['home','classes','pricing','contact'],
    frontend='html',
    backend='django',
    database='postgresql'
)
print('Calling Gemini...')
files, zb = generate_project_code(p)
has_preview = 'preview/index.html' in files
preview_size = len(files.get('preview/index.html',''))
is_gemini = preview_size > 8000
src = 'GEMINI AI' if is_gemini else 'SKELETON FALLBACK'
print('Source:', src)
print('preview/index.html:', preview_size, 'chars')
print('Files:', sorted(files.keys()))
print('Preview start:', files.get('preview/index.html','')[:200])
