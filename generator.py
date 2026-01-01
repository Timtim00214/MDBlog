import os
import markdown
import shutil

# 配置
SOURCE_DIR = 'articles'  # md文件存放目录
OUTPUT_DIR = 'public'    # 网页输出目录

# --- 核心修改：使用了 github-markdown-dark.css，并修改了 body 背景色 ---
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <!-- 引入 Dark 版本的 CSS -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.2.0/github-markdown-dark.min.css">
    <style>
        /* 1. 设置整个网页背景为 GitHub 深色 */
        body {{
            background-color: #0d1117; 
            margin: 0;
            padding: 45px;
        }}
        
        /* 2. 限制文章宽度并居中 */
        .markdown-body {{
            box-sizing: border-box;
            min-width: 200px;
            max-width: 980px;
            margin: 0 auto;
            /* 背景色设为透明，以便与 body 融合，或者强制设为深色 */
            background-color: #0d1117; 
        }}
        
        @media (max-width: 767px) {{
            body {{ padding: 15px; }}
        }}

        /* 3. 顶部导航栏样式（适配深色模式） */
        .nav-bar {{
            max-width: 980px;
            margin: 0 auto 20px auto;
            padding-bottom: 10px;
            border-bottom: 1px solid #30363d; /* 深色边框 */
        }}
        .nav-bar a {{
            text-decoration: none;
            color: #58a6ff; /* 浅蓝色链接，在黑底上更清晰 */
            font-weight: bold;
        }}
        .nav-bar a:hover {{
            text-decoration: underline;
        }}
    </style>
</head>
<body>
    <div class="nav-bar">
        <a href="index.html">← 返回文章列表</a>
    </div>
    <article class="markdown-body">
        {content}
    </article>
</body>
</html>
"""

INDEX_TEMPLATE = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>我的文章列表</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.2.0/github-markdown-dark.min.css">
    <style>
        body {{
            background-color: #0d1117;
            margin: 0;
            padding: 45px;
        }}
        .markdown-body {{
            box-sizing: border-box;
            min-width: 200px;
            max-width: 980px;
            margin: 0 auto;
            background-color: #0d1117;
        }}
        /* 列表页的特殊样式调整 */
        h1 {{ border-bottom: 1px solid #30363d; padding-bottom: .3em; color: #c9d1d9; }}
        a {{ color: #58a6ff; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        ul {{ line-height: 2; }}
    </style>
</head>
<body>
    <article class="markdown-body">
        <h1>📑 我的文章列表</h1>
        <ul>
            {links}
        </ul>
    </article>
</body>
</html>
"""

def convert_md_to_html():
    if os.path.exists(OUTPUT_DIR):
        shutil.rmtree(OUTPUT_DIR)
    os.makedirs(OUTPUT_DIR)

    if not os.path.exists(SOURCE_DIR):
        print(f"错误: 找不到 '{SOURCE_DIR}' 文件夹。")
        return

    files = [f for f in os.listdir(SOURCE_DIR) if f.endswith('.md')]
    links = []

    print(f"正在以 [暗黑模式] 处理 {len(files)} 篇文章...")

    for filename in files:
        filepath = os.path.join(SOURCE_DIR, filename)
        
        with open(filepath, 'r', encoding='utf-8') as f:
            md_content = f.read()

        html_content = markdown.markdown(md_content, extensions=['extra', 'fenced_code', 'tables'])

        output_filename = filename.replace('.md', '.html')
        title = filename.replace('.md', '')

        final_html = HTML_TEMPLATE.format(title=title, content=html_content)

        with open(os.path.join(OUTPUT_DIR, output_filename), 'w', encoding='utf-8') as f:
            f.write(final_html)
        
        links.append(f'<li><a href="{output_filename}">{title}</a></li>')
        print(f"✔ 已转换: {filename}")

    index_html = INDEX_TEMPLATE.format(links='\n'.join(links))
    with open(os.path.join(OUTPUT_DIR, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(index_html)

    print("-" * 30)
    print(f"完成！请打开 {OUTPUT_DIR}/index.html 查看暗黑风格效果。")

if __name__ == "__main__":
    convert_md_to_html()