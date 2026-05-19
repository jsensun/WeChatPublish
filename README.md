# 大圣公众号文章排版工具

把你写的 Markdown 丢进去，一键输出符合公众号规范的 HTML，直接复制到编辑器就行。

## 快速开始

直接用浏览器打开 `editor.html`，左侧写 Markdown，右侧实时预览，点"复制HTML"即可粘贴到公众号后台。

## 功能

- **橘色主题排版**：自动套用你习惯的 CSS（H2 标题带橘色左边栏、字间距 1px、行高 2.0）
- **标点自动转换**：英文逗号/冒号/句号等自动转为中文标点
- **图片占位**：`[图片1：描述]` 自动转成 SVG 占位图，到公众号后台直接点击替换
- **列表智能解析**：Markdown 列表自动转为无序列表
- **链接统一橘色**：所有链接自动加橘色 `#ff6600`

## 用法

```bash
# 基础用法（输出同名.html）
python wechat_publish.py article.md

# 指定输出文件名
python wechat_publish.py article.md -o output.html

# 使用自定义CSS（可选）
python wechat_publish.py article.md --css custom.css
```

## Markdown 写法对照

| Markdown | 效果 |
|---|---|
| `# 标题` | 文章大标题（居中） |
| `## 章节标题` | 带橘色左边栏的章节标题 |
| `**加粗**` | 加粗 |
| `[文字](链接)` | 橘色链接 |
| `[图片1：请替换为截图]` | SVG 占位图 |
| `- 列表项` | 无序列表 |
| `---` | 分隔线 |

## 工作流程

1. 用任何编辑器写好 Markdown（推荐 Typora / VS Code）
2. 运行 `python wechat_publish.py xxx.md`
3. 用浏览器打开生成的 HTML
4. `Ctrl+A` 全选 → `Ctrl+C` 复制
5. 粘贴到公众号编辑器
6. 点击占位图替换为真实截图
7. 预览 → 发文

## 文件说明

| 文件 | 用途 |
|---|---|---|
| `editor.html` | **在线排版工具**（浏览器直接打开，左侧写 Markdown 右侧实时预览） |
| `wechat_publish.py` | 命令行脚本（从 .md 文件生成 HTML） |
| `article_example.md` | 示例文章（你可以参考格式） |
