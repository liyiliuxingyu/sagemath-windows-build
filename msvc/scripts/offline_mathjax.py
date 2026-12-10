
"""Make the built Sage HTML docs work offline: local MathJax."""
import os
import shutil
import sys

ENVROOT = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
MATHJAX_SRC = os.path.join(ENVROOT, 'share', 'mathjax')
HTML_ROOT = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc\html'
STATIC = os.path.join(HTML_ROOT, '_static')
MATHJAX_DST = os.path.join(STATIC, 'mathjax')
CDN_PREFIX = 'https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js'
ABS_PREFIX = os.path.join(MATHJAX_SRC, 'tex-chtml.js')

def install_assets():
    if not os.path.isdir(MATHJAX_SRC):
        raise SystemExit('MathJax source missing: %s' % MATHJAX_SRC)
    if os.path.isdir(MATHJAX_DST):
        shutil.rmtree(MATHJAX_DST)
    shutil.copytree(MATHJAX_SRC, MATHJAX_DST)
    n = sum(len(files) for _, _, files in os.walk(MATHJAX_DST))
    print('copied MathJax assets: %d files -> %s' % (n, MATHJAX_DST))

def rewrite_html():
    changed = 0
    total = 0
    for root, dirs, files in os.walk(HTML_ROOT):
        dirs[:] = [d for d in dirs if d not in ('_static', '_sources', '.doctrees')]
        for fn in files:
            if not fn.endswith('.html'):
                continue
            path = os.path.join(root, fn)
            total += 1
            try:
                with open(path, encoding='utf-8', errors='replace') as f:
                    text = f.read()
            except OSError:
                continue
            if CDN_PREFIX not in text and ABS_PREFIX not in text:
                continue
            rel = os.path.relpath(MATHJAX_DST, root).replace(os.sep, '/')
            rel = rel + '/tex-chtml.js'
            new = text.replace(CDN_PREFIX, rel).replace(ABS_PREFIX, rel)
            if new != text:
                with open(path, 'w', encoding='utf-8', newline='') as f:
                    f.write(new)
                changed += 1
    print('html files scanned: %d, rewritten: %d' % (total, changed))

def verify():
    bad = 0
    checked = 0
    for root, dirs, files in os.walk(HTML_ROOT):
        dirs[:] = [d for d in dirs if d not in ('_static', '_sources', '.doctrees')]
        for fn in files:
            if not fn.endswith('.html'):
                continue
            path = os.path.join(root, fn)
            with open(path, encoding='utf-8', errors='replace') as f:
                text = f.read()
            if CDN_PREFIX in text or 'cdn.jsdelivr.net/npm/mathjax' in text:
                bad += 1
                if bad <= 5:
                    print('still CDN:', path)
            if '/_static/mathjax/tex-chtml.js' in text or '_static/mathjax/tex-chtml.js' in text:
                checked += 1
    print('files still using MathJax CDN:', bad)
    print('files referencing local MathJax:', checked)

def main():
    install_assets()
    rewrite_html()
    verify()

if __name__ == '__main__':
    main()
