#!/usr/bin/env python3
"""Convert GIST 415 D2L markdown instruction files to UA CourseMaker HTML format."""

import os
import re

HTML_HEADER = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <link rel="stylesheet" href="https://coursemaker.arizona.edu/sites/default/files/shared/CourseMaker/Assets/Stylesheets/main-styles.css">
</head>
<body>
<div class="uacm-container">
<h1 class="uacm-text-center">{title}</h1>
'''

HTML_FOOTER = '''</div>
<script src="https://coursemaker.arizona.edu/sites/default/files/shared/CourseMaker/Assets/Scripts/custom-script.js"></script>
</body>
</html>'''


def escape_html(text):
    """Escape basic HTML entities in plain text (not in already-tagged content)."""
    return text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def inline_format(text):
    """Convert inline markdown (bold, code, links) to HTML."""
    result = ''
    # Split on code spans first to avoid processing markdown inside them
    parts = re.split(r'(`[^`\n]+`)', text)
    for part in parts:
        if part.startswith('`') and part.endswith('`') and len(part) > 1:
            inner = escape_html(part[1:-1])
            result += f'<code>{inner}</code>'
        else:
            p = part.replace('&', '&amp;')
            # Bold+italic
            p = re.sub(r'\*\*\*([^*]+)\*\*\*', r'<strong><em>\1</em></strong>', p)
            # Bold
            p = re.sub(r'\*\*([^*\n]+)\*\*', r'<strong>\1</strong>', p)
            # Italic
            p = re.sub(r'\*([^*\n]+)\*', r'<em>\1</em>', p)
            # Links [text](url)
            p = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', p)
            result += p
    return result


def convert_md_to_html(md_content):
    lines = md_content.split('\n')

    # Extract H1 title
    title = 'GIST 415 Assignment'
    for line in lines:
        if line.startswith('# '):
            title = line[2:].strip()
            break

    html = []
    i = 0
    in_code_block = False
    code_lines = []
    in_ul = False
    in_ol = False
    in_checklist = False
    in_blockquote = False
    para_lines = []

    def flush_para():
        nonlocal para_lines
        if para_lines:
            text = ' '.join(para_lines).strip()
            if text:
                html.append(f'<p>{inline_format(text)}</p>')
            para_lines = []

    def close_ul():
        nonlocal in_ul, in_checklist
        if in_ul:
            html.append('</ul>')
            in_ul = False
            in_checklist = False

    def close_ol():
        nonlocal in_ol
        if in_ol:
            html.append('</ol>')
            in_ol = False

    def close_lists():
        close_ul()
        close_ol()

    def close_blockquote():
        nonlocal in_blockquote
        if in_blockquote:
            html.append('</blockquote>')
            in_blockquote = False

    while i < len(lines):
        line = lines[i]
        raw = line  # keep original for code blocks

        # ── Code block fence ────────────────────────────────────────────────
        if re.match(r'^```', line):
            if in_code_block:
                code = escape_html('\n'.join(code_lines))
                html.append(f'<pre style="white-space: pre-wrap; word-break: break-word;">{code}</pre>')
                code_lines = []
                in_code_block = False
            else:
                close_lists()
                close_blockquote()
                flush_para()
                in_code_block = True
            i += 1
            continue

        if in_code_block:
            code_lines.append(raw)
            i += 1
            continue

        # ── Horizontal rule ─────────────────────────────────────────────────
        if re.match(r'^-{3,}$', line.strip()):
            close_lists()
            close_blockquote()
            flush_para()
            html.append('<hr>')
            i += 1
            continue

        # ── Headings ────────────────────────────────────────────────────────
        if line.startswith('# '):
            close_lists(); close_blockquote(); flush_para()
            # H1 already used as page title — skip
            i += 1
            continue

        if line.startswith('## '):
            close_lists(); close_blockquote(); flush_para()
            html.append(f'<h2>{inline_format(line[3:].strip())}</h2>')
            i += 1
            continue

        if line.startswith('### '):
            close_lists(); close_blockquote(); flush_para()
            html.append(f'<h3>{inline_format(line[4:].strip())}</h3>')
            i += 1
            continue

        if line.startswith('#### '):
            close_lists(); close_blockquote(); flush_para()
            html.append(f'<h4>{inline_format(line[5:].strip())}</h4>')
            i += 1
            continue

        # ── Blockquote ──────────────────────────────────────────────────────
        if line.startswith('> '):
            close_lists(); flush_para()
            if not in_blockquote:
                html.append('<blockquote style="border-left: 4px solid #ccc; margin: 1em 0; padding: 0.5em 1em; background: #f9f9f9;">')
                in_blockquote = True
            html.append(f'<p>{inline_format(line[2:].strip())}</p>')
            i += 1
            continue

        if in_blockquote and not line.startswith('> '):
            close_blockquote()

        # ── Table ───────────────────────────────────────────────────────────
        if line.startswith('|'):
            close_lists(); close_blockquote(); flush_para()
            table_rows = []
            while i < len(lines) and lines[i].startswith('|'):
                table_rows.append(lines[i])
                i += 1
            html.append('<table border="1" style="border-collapse: collapse; width: 100%; margin: 1em 0;">')
            header_done = False
            for row in table_rows:
                if re.match(r'^\|[-| :]+\|$', row):
                    continue  # separator row
                cells = [c.strip() for c in row.strip('|').split('|')]
                tag = 'th' if not header_done else 'td'
                bg = ' style="background:#f2f2f2; padding:6px 12px;"' if not header_done else ' style="padding:6px 12px;"'
                html.append('<tr>')
                for cell in cells:
                    html.append(f'<{tag}{bg}>{inline_format(cell)}</{tag}>')
                html.append('</tr>')
                header_done = True
            html.append('</table>')
            continue

        # ── Checklist items  - [ ] or - [x] ─────────────────────────────────
        if re.match(r'^- \[[ xX]\]', line):
            close_ol(); close_blockquote(); flush_para()
            if not in_ul:
                html.append('<ul style="list-style: none; padding-left: 0;">')
                in_ul = True
                in_checklist = True
            checked = 'checked' if re.match(r'^- \[[xX]\]', line) else ''
            text = re.sub(r'^- \[[ xX]\] ', '', line)
            html.append(f'<li><input type="checkbox" {checked}> {inline_format(text)}</li>')
            i += 1
            continue

        # ── Unordered list ───────────────────────────────────────────────────
        if re.match(r'^[-*] ', line):
            close_ol(); close_blockquote(); flush_para()
            if in_checklist:
                close_ul()
            if not in_ul:
                html.append('<ul>')
                in_ul = True
            text = re.sub(r'^[-*] ', '', line)
            html.append(f'<li>{inline_format(text)}</li>')
            i += 1
            continue

        # ── Ordered list ─────────────────────────────────────────────────────
        if re.match(r'^\d+\. ', line):
            close_ul(); close_blockquote(); flush_para()
            if not in_ol:
                html.append('<ol>')
                in_ol = True
            text = re.sub(r'^\d+\. ', '', line)
            html.append(f'<li>{inline_format(text)}</li>')
            i += 1
            continue

        # ── Empty line ───────────────────────────────────────────────────────
        if line.strip() == '':
            close_lists()
            close_blockquote()
            flush_para()
            i += 1
            continue

        # ── Regular paragraph text ───────────────────────────────────────────
        if in_ul or in_ol:
            close_lists()
        para_lines.append(line.strip())
        i += 1

    # Flush any remaining state
    close_lists()
    close_blockquote()
    flush_para()

    return title, '\n'.join(html)


def main():
    base_dir = os.path.join(os.path.dirname(__file__))

    converted = 0
    for module_dir in sorted(os.listdir(base_dir)):
        module_path = os.path.join(base_dir, module_dir)
        if not os.path.isdir(module_path):
            continue
        if not module_dir.startswith('module-'):
            continue

        for filename in sorted(os.listdir(module_path)):
            if not filename.endswith('.md'):
                continue

            md_path = os.path.join(module_path, filename)
            html_filename = filename.replace('.md', '.html')
            html_path = os.path.join(module_path, html_filename)

            with open(md_path, 'r', encoding='utf-8') as f:
                content = f.read()

            title, body = convert_md_to_html(content)

            full_html = HTML_HEADER.format(title=title) + '\n' + body + '\n' + HTML_FOOTER

            with open(html_path, 'w', encoding='utf-8') as f:
                f.write(full_html)

            print(f'  OK {module_dir}/{html_filename}')
            converted += 1

    print(f'\nDone — {converted} HTML files generated.')


if __name__ == '__main__':
    main()
