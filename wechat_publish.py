#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号文章排版自动化工具 (wechat_publish.py)
用途：将 Markdown 格式文章自动转换为符合公众号规范的 HTML
用法：python wechat_publish.py article.md
"""

import sys
import re
import base64
import argparse
import html as html_module
from pathlib import Path

try:
    import markdown
except ImportError:
    print("缺少依赖：markdown。请运行：python -m pip install markdown")
    sys.exit(1)


# ============ CSS 模板（橘色公众号主题） ============
CSS_TEMPLATE = """
<style type="text/css">
  body {
    font-family: -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
    font-size: 15px;
    line-height: 2.0;
    letter-spacing: 1px;
    color: #333;
    background: #fff;
    margin: 0;
    padding: 16px;
  }
  h1 {
    font-size: 24px;
    font-weight: bold;
    text-align: center;
    margin: 0 0 12px 0;
    color: #222;
    line-height: 1.4;
  }
  h2 {
    font-size: 20px;
    font-weight: bold;
    color: #222;
    border-left: 5px solid #ff6600;
    padding-left: 12px;
    margin: 30px 0 15px 0;
    line-height: 1.4;
  }
  h3 {
    font-size: 18px;
    font-weight: bold;
    color: #333;
    margin: 24px 0 12px 0;
    line-height: 1.4;
  }
  h4, h5, h6 {
    font-size: 16px;
    font-weight: bold;
    color: #333;
    margin: 20px 0 10px 0;
    line-height: 1.4;
  }
  p {
    margin: 0 0 16px 0;
    text-align: justify;
    word-break: break-word;
  }
  a {
    color: #ff6600 !important;
    font-weight: bold !important;
    text-decoration: none !important;
    border-bottom: none !important;
  }
  ul, ol {
    margin: 10px 0;
    padding-left: 24px;
  }
  li {
    margin-bottom: 8px;
    line-height: 2.0;
  }
  img {
    max-width: 100%;
    width: 100%;
    height: auto;
    display: block;
    margin: 15px 0;
  }
  hr {
    border: none;
    border-top: 1px solid #e0e0e0;
    margin: 25px 0;
  }
  blockquote {
    border-left: 4px solid #ff6600;
    background: #fff8f2;
    padding: 12px 16px;
    margin: 15px 0;
    color: #555;
    font-size: 14px;
  }
  blockquote p {
    margin: 0;
  }
  strong, b {
    color: #222;
    font-weight: bold;
  }
  code {
    background: #f5f5f5;
    padding: 2px 6px;
    border-radius: 3px;
    font-size: 14px;
    color: #c7254e;
    font-family: "SFMono-Regular",Consolas,"Liberation Mono",Menlo,Courier,monospace;
  }
  pre {
    background: #f8f8f8;
    padding: 12px 16px;
    border-radius: 4px;
    overflow-x: auto;
    margin: 15px 0;
  }
  pre code {
    background: none;
    padding: 0;
    color: #333;
    font-size: 13px;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 15px 0;
    font-size: 14px;
  }
  th, td {
    border: 1px solid #e0e0e0;
    padding: 8px 12px;
    text-align: left;
  }
  th {
    background: #fafafa;
    font-weight: bold;
  }
</style>
"""


# ============ 工具函数 ============

def create_placeholder_image(text="图片占位"):
    """生成 SVG 占位图，返回 base64 data URI"""
    safe_text = html_module.escape(text)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="200" viewBox="0 0 400 200">
<rect width="400" height="200" fill="#f5f5f5" stroke="#ddd" stroke-width="2" stroke-dasharray="6,4"/>
<text x="50%" y="45%" dominant-baseline="middle" text-anchor="middle" fill="#999" font-size="16" font-family="sans-serif">{safe_text}</text>
<text x="50%" y="65%" dominant-baseline="middle" text-anchor="middle" fill="#bbb" font-size="12" font-family="sans-serif">点击替换图片</text>
</svg>'''
    encoded = base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{encoded}"


def convert_commas(text):
    """
    将正文中的英文逗号替换为中文逗号。
    保护区域：代码块、行内代码、Markdown 链接、图片、裸 URL。
    """
    pattern = re.compile(r"""
        (```[\s\S]*?```)
        |(`[^`]*`)
        |(\[.*?\]\(.*?\))
        |(!\[.*?\]\(.*?\))
        |(https?://[^\s\)]+)
    """, re.VERBOSE)

    result = []
    last_end = 0
    for m in pattern.finditer(text):
        start, end = m.span()
        result.append(text[last_end:start].replace(",", "，"))
        result.append(m.group())
        last_end = end
    result.append(text[last_end:].replace(",", "，"))
    return "".join(result)


def preprocess_smart_lists(text):
    """
    智能列表转换：识别常见列表格式并转为标准 Markdown 无序列表。
    支持：
      1. 内容 / 1、内容 / （1）内容 / 【要点】内容
      功能1：内容 / 支持：内容 / 包含：内容 等
    """
    lines = text.split("\n")
    new_lines = []
    short_para_buffer = []

    list_prefix_re = re.compile(
        r"^(\s*)"
        r"((?:\d+[\.\、]\s+)"
        r"|(?:[\（\(]\d+[\）\)]\s+)"
        r"|(?:【[^】]+】\s+)"
        r"|(?:功能\s*\d*[：:]\s+)"
        r"|(?:第\s*\d+\s*[点条]\s*[：:]?\s*))"
        r"(.+)$"
    )

    def is_special(line_stripped):
        return line_stripped.startswith(
            ("- ", "* ", "+ ", "#", ">", "|", "```", "---", "***", "* * *")
        )

    def flush_short():
        nonlocal short_para_buffer
        count = len(short_para_buffer)
        if count >= 2:
            for sline in short_para_buffer:
                s = sline.strip()
                if s.startswith("- ") or s.startswith("* "):
                    new_lines.append(sline)
                else:
                    new_lines.append("- " + s)
        elif count == 1:
            new_lines.append(short_para_buffer[0])
        short_para_buffer = []

    for line in lines:
        stripped = line.strip()
        if not stripped:
            flush_short()
            new_lines.append(line)
            continue

        if is_special(stripped):
            flush_short()
            new_lines.append(line)
            continue

        m = list_prefix_re.match(stripped)
        if m:
            flush_short()
            new_lines.append("- " + m.group(3))
            continue

        # 启发式：短句（<=40字且无句号）可能为列表项
        if (len(stripped) <= 40
                and not stripped.endswith("。")
                and "。" not in stripped
                and not stripped.endswith(".")
                and len(stripped) > 3):
            short_para_buffer.append(line)
            continue

        flush_short()
        new_lines.append(line)

    flush_short()
    return "\n".join(new_lines)


def preprocess_images(text):
    """
    处理图片占位符：
      - ![描述](placeholder) / ![描述]() → SVG 占位图
      - [图片：描述] / [image: desc] → SVG 占位图
    """
    def replacer(m):
        alt_text = m.group(1).strip() or "图片占位"
        return f"![{alt_text}]({create_placeholder_image(alt_text)})"

    # Markdown 图片占位
    text = re.sub(
        r"!\[(.*?)\]\((?:placeholder|#|)\)",
        replacer, text, flags=re.IGNORECASE
    )
    # [图片：描述] 特殊标记
    text = re.sub(
        r"\[(?:图片|image)[：:]\s*(.*?)\]",
        replacer, text, flags=re.IGNORECASE
    )
    return text


def postprocess_html(html_content):
    """为缺失样式的 <a> 标签补充兜底样式"""
    def link_replacer(m):
        tag = m.group(0)
        if "style=" in tag:
            return tag
        return tag.replace(
            ">",
            ' style="color:#ff6600;font-weight:bold;text-decoration:none;" >'
        )
    return re.sub(r'<a\s+[^>]*>', link_replacer, html_content)


def build_html(body_html, title=""):
    """将 body HTML 嵌入完整 HTML 模板"""
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html_module.escape(title)}</title>
  {CSS_TEMPLATE}
</head>
<body>
{body_html}
</body>
</html>
"""


def extract_title(md_text):
    """提取一级标题作为文章标题"""
    for line in md_text.split("\n"):
        stripped = line.strip()
        if stripped.startswith("# ") and not stripped.startswith("## "):
            return stripped[2:].strip()
    return ""


# ============ 主流程 ============

def main():
    parser = argparse.ArgumentParser(
        description="微信公众号文章排版工具：Markdown 转可直接粘贴到公众号的 HTML",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python wechat_publish.py article.md
  python wechat_publish.py article.md -o output.html
  python wechat_publish.py article.md --no-smart-list
        """
    )
    parser.add_argument("input", help="输入的 Markdown 文件路径")
    parser.add_argument(
        "-o", "--output",
        help="输出的 HTML 文件路径（默认与输入同名，扩展名改为.html）"
    )
    parser.add_argument(
        "--no-smart-list", action="store_true",
        help="禁用智能列表转换"
    )
    parser.add_argument(
        "--no-comma", action="store_true",
        help="禁用英文逗号转中文逗号"
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"错误：文件不存在 - {input_path}")
        sys.exit(1)
    if not input_path.is_file():
        print(f"错误：指定的路径不是文件 - {input_path}")
        sys.exit(1)

    try:
        md_text = input_path.read_text(encoding="utf-8")
    except Exception as e:
        print(f"错误：无法读取文件 - {e}")
        sys.exit(1)

    # 预处理
    if not args.no_comma:
        md_text = convert_commas(md_text)
    md_text = preprocess_images(md_text)
    if not args.no_smart_list:
        md_text = preprocess_smart_lists(md_text)

    # Markdown → HTML
    try:
        body_html = markdown.markdown(
            md_text,
            extensions=["extra", "nl2br", "toc"],
            extension_configs={"toc": {"permalink": ""}}
        )
    except Exception as e:
        print(f"错误：Markdown 解析失败 - {e}")
        sys.exit(1)

    body_html = postprocess_html(body_html)
    title = extract_title(md_text)
    full_html = build_html(body_html, title)

    output_path = Path(args.output) if args.output else input_path.with_suffix(".html")
    try:
        output_path.write_text(full_html, encoding="utf-8")
    except Exception as e:
        print(f"错误：无法写入文件 - {e}")
        sys.exit(1)

    print(f"✅ 转换成功！输出文件：{output_path.resolve()}")
    print(f"📄 文章标题：{title or '（未识别到一级标题）'}")
    print("💡 提示：打开 HTML 文件，复制 <body> 标签内的内容到公众号编辑器即可。")


if __name__ == "__main__":
    main()
