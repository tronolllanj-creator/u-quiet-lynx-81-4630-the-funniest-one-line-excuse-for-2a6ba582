import os
import sys

LINE = "Nine minutes to rehearse being human: lines, posture, the right eye contact for emails."

output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(output_dir, exist_ok=True)

content = LINE + '\n'

if not (1 <= len(content) <= 120 and content.strip() and content.count(chr(10)) == 1):
    raise ValueError('validation failed')

primary_path = os.path.join(output_dir, 'entry.txt')
with open(primary_path, 'w', encoding='utf-8') as f:
    f.write(content)

if output_dir != '/output':
    try:
        os.makedirs('/output', exist_ok=True)
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(content)
    except Exception:
        pass

print(primary_path, len(content))