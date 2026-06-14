import os

files = [
    r'c:\Users\sidhe\Desktop\merge\frontend\src\app\return\[orderId]\page.tsx',
    r'c:\Users\sidhe\Desktop\merge\frontend\src\app\return\[orderId]\evaluate\page.tsx',
    r'c:\Users\sidhe\Desktop\merge\frontend\src\app\resale\[orderId]\page.tsx',
]

BACKEND_CONST = 'const BACKEND_URL = process.env.NEXT_PUBLIC_BACKEND_URL || "http://localhost:8000";'

for f in files:
    if not os.path.exists(f):
        print(f'NOT FOUND: {f}')
        continue
    with open(f, 'r', encoding='utf-8') as fh:
        content = fh.read()
    
    old_grade = '"http://localhost:8000/api/grade"'
    new_grade = '`${BACKEND_URL}/api/grade`'
    old_resale = '"http://localhost:8000/api/resale-verify"'
    new_resale = '`${BACKEND_URL}/api/resale-verify`'
    
    changed = False
    if old_grade in content:
        content = content.replace(old_grade, new_grade)
        changed = True
    if old_resale in content:
        content = content.replace(old_resale, new_resale)
        changed = True
    
    if changed:
        # inject the const after first "use client"; or after the first import
        if BACKEND_CONST not in content:
            insert_after = '"use client";'
            if insert_after in content:
                content = content.replace(insert_after, insert_after + '\n\n' + BACKEND_CONST, 1)
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(content)
        print(f'Fixed: {f}')
    else:
        print(f'No change needed: {f}')
