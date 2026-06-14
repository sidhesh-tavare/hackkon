import os
import re

def fix_mojibake(text):
    replacements = {
        'â€”': '—',
        'â„¢': '™',
        'Â·': '·',
        'â€“': '–',
        'ðŸŒ±': '🌱',
        'ðŸ‡®ðŸ‡³': '🇮🇳',
        'â–¼': '▼',
        'âœ“': '✓'
    }
    for bad, good in replacements.items():
        text = text.replace(bad, good)
    return text

def process_directory(directory):
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith('.ts') or file.endswith('.tsx'):
                filepath = os.path.join(root, file)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    fixed_content = fix_mojibake(content)
                    
                    if fixed_content != content:
                        with open(filepath, 'w', encoding='utf-8') as f:
                            f.write(fixed_content)
                        print(f"Fixed: {filepath}")
                except Exception as e:
                    print(f"Error processing {filepath}: {e}")

process_directory(r'c:\Users\sidhe\Desktop\merge\frontend\src')

print("Fixed!")
