# 大圣公众号排版工具 / WeChat Article Formatter

[![Platform](https://img.shields.io/badge/Platform-Web%20%7C%20Python-blue)]() [![License](https://img.shields.io/badge/License-MIT-green)]()

## The Problem / 痛点

**EN:** Writing WeChat public account (公众号) articles is half writing, half formatting. Markdown isn't supported natively — you have to manually set heading styles, link colors, spacing, and punctuation in the editor. Repeat every single article. This tool does it in one click.

**中文：** 写公众号文章，一半时间在排版。公众号编辑器不支持 Markdown，标题样式、链接颜色、字间距、行高、中英文标点都得手动调。每篇文章都得来一遍。这个工具一键搞定。

## The Solution / 解决方案

**EN:** Two ways to use — your choice:

**中文：** 两种使用方式，任选其一：

| Method / 方式 | Description / 说明 |
|---|---|
| **🌐 Online Editor** (`editor.html`) | Open in browser, write Markdown on the left, preview in real time on the right, click "复制HTML" and paste into WeChat editor. 浏览器打开即用，左侧写 Markdown 右侧实时预览 |
| **⚡ CLI Tool** (`wechat_publish.py`) | `python wechat_publish.py article.md` → generates ready-to-paste HTML file. 命令行一键生成 |

---

## Features / 功能

| English | 中文 |
|---|---|
| **Orange theme** — H2 titles get orange left border, 1px letter-spacing, 2.0 line-height | **橘色主题** — H2 标题带橘色左边栏，字间距 1px，行高 2.0 |
| **Punctuation auto-convert** — `,` `!` `?` `:` `.` `(` `)` → Chinese fullwidth | **标点自动转换** — 英文标点自动转中文全角 |
| **Image placeholders** — `(图片1：描述)` → SVG placeholder, click to replace in WeChat | **图片占位** — `(图片1：描述)` 自动生成占位 SVG，到后台直接点替换 |
| **Smart lists** — Markdown `- item` → `<ul>` with proper spacing | **智能列表** — Markdown 列表自动转格式统一的无序列表 |
| **Code blocks** — triple-backtick → styled `<pre><code>` with syntax hint | **代码块** — 三反引号代码块自动美化 |
| **Link styling** — all links get `#ff6600` orange | **链接统一样式** — 所有链接自动橘色 `#ff6600` |
| **Real-time preview** — type on left, see result on right instantly | **实时预览** — 左侧输入右侧即时渲染 |

---

## Quick Start / 快速上手

### 🌐 Online Editor（推荐 / Recommended）

Just double-click `editor.html` — no server, no install, nothing.

直接双击 `editor.html` 在浏览器中打开即可使用，无需安装任何环境。

```
① 左侧写 Markdown → ② 右侧实时预览 → ③ 点击「复制HTML」→ ④ 粘贴到公众号编辑器
```

### ⚡ CLI Tool

```bash
# Basic / 基础用法
python wechat_publish.py article.md

# Custom output / 指定输出文件
python wechat_publish.py article.md -o output.html

# Custom CSS / 自定义样式
python wechat_publish.py article.md --css custom.css
```

---

## Markdown Reference / 写法对照

| Markdown | Preview / 预览效果 |
|---|---|
| `# 文章标题` | 居中大标题 |
| `## 章节标题` | 带橘色左边栏的标题 |
| `**加粗文字**` | **加粗文字** |
| `[链接文字](https://.../)` | [橘色链接](#) |
| `(图片1：替换为截图)` | SVG 占位图 |
| `- 列表项一` | • 列表项一 |
| `---` | 分隔线 |
| `` ```code``` `` | 代码块 |

---

## Project Structure / 项目结构

```
WeChatPublish/
├── editor.html              # 🌐 Online editor (open in browser)
├── wechat_publish.py        # ⚡ CLI conversion tool
├── article_example.md       # 📝 Example article
├── article.md               # 📝 Sample article for reference
├── screenshots/             # 🖼️ Demo screenshots
├── .gitignore
└── README.md
```

---

## Demo / 演示

> Screenshots coming soon — open `editor.html` to see it in action!
>
> 截图即将补充 — 打开 `editor.html` 即可体验效果！

---

## FAQ / 常见问题

**Q: Do I need to install anything for `editor.html`? / 使用 `editor.html` 需要安装什么吗？**
A: Nothing at all. It's a single HTML file, open it in any modern browser and it just works. / 完全不需要。单个 HTML 文件，任何现代浏览器直接打开即可。

**Q: Can I use my own CSS theme? / 可以自定义 CSS 主题吗？**
A: Yes! The CLI tool supports `--css custom.css`. For the online editor, just modify the `<style>` section inside `editor.html`. / 可以！命令行支持 `--css custom.css`，在线编辑器直接改 `editor.html` 里的 `<style>` 即可。

**Q: The punctuation conversion is too aggressive / 标点转换太激进了**
A: The converter is designed for WeChat articles where fullwidth punctuation is standard. You can disable it by commenting out the `convertPunctuation()` call in `editor.html:444`. / 这是为公众号文章设计的，中文全角标点是规范。如需关闭，注释掉 `editor.html:444` 的 `convertPunctuation()` 调用即可。

**Q: Can images be automatically uploaded? / 图片能自动上传吗？**
A: No — WeChat's image upload API is not publicly available. The tool generates placeholders that you click to replace in the WeChat editor. / 不能。微信公众号的图片上传接口不对外开放，工具生成占位图后需在公众号后台手动替换。

---

## License / 许可证

MIT License — free to use, modify, and distribute.
MIT 许可协议 — 可自由使用、修改、分发。
