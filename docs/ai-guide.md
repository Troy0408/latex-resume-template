# 用 AI 生成简历

你可以先把旧简历、项目笔记或经历要点交给 AI。AI 会补问必要信息，给你核对一版内容，再按你选择的格式生成 Word 或 XeLaTeX PDF。

## 复制给 AI

有终端能力的 AI 可以直接打开本地项目，或读取解压后的仓库 ZIP。普通聊天里可以上传本指南、[虚构资料示例](../examples/resume-data.json)和 [Word 模板](../examples/resume.docx)，再发送下面这段话。

```text
请用这个仓库的模板帮我做简历。先读仓库里的 AGENTS.md 和 docs/ai-guide.md，以及我上传或粘贴的资料。已有信息直接使用，集中问我投递场景、输出格式（Word、LaTeX PDF 或两者）和会影响定稿的缺项。照片和联系方式我可以跳过。

按目标调整板块顺序和要点，保留我提供的事实。缺少或相互冲突的日期、成绩、数据和个人分工，请问我或省略。先给我看简历文字，等我确认后，再按仓库的 JSON 示例整理资料并调用生成脚本。请核对产物并给我文件链接。

如果能运行 Python 但没有 XeLaTeX，请给我已生成的 Word 文件（如有）和可上传 Overleaf 的 LaTeX 源码 ZIP。如果只能聊天，请给我按板块排好的 Word 可粘贴稿，并告诉我如何在 Word 导出 PDF。
```

## 根据你的环境操作

| 你的环境 | 怎么拿到文件 |
| --- | --- |
| AI 可访问仓库并运行终端 | 选择格式并确认整理稿后，由 AI 运行脚本并交付文件。 |
| AI 可运行 Python，环境没有 XeLaTeX | 选择 Word，或请 AI 生成 `resume-latex.zip`。在 Overleaf 新建项目，上传 ZIP，将主文件设为 `resume-zh_CN.tex`，编译器设为 **XeLaTeX**，然后点击 **Recompile** 下载 PDF。选择含 `fontawesome6` 的 TeX Live 版本。 |
| AI 只能聊天 | 复制 AI 的分板块定稿，替换 Word 模板的示例文本。尽量在原段落内替换，以保留日期制表位和列表样式。在 Word 中通过 **文件 → 另存为 → PDF** 导出 PDF。需要 XeLaTeX 版式时，可将 AI 整理的 JSON 交给能运行脚本的环境，生成源码 ZIP。 |

## 手动运行同一个生成脚本

从仓库根目录执行。使用 Python 3.10 或更新版本。先把示例 JSON 复制到 `build/personal/`，替换为自己的资料。将 `photo` 改为个人照片的相对路径，或删除该字段以收起照片栏。以下命令生成 Word 版。如系统使用 `python3` 或 `py -3` 启动 Python，可以替换命令中的 `python`。

```sh
python -m pip install python-docx
python scripts/build_resume.py build/personal/my-resume.json --format docx
```

| 格式参数 | 输出 |
| --- | --- |
| `--format docx`（默认） | `resume.docx`，无需 Word 或 TeX |
| `--format pdf` | `resume.pdf` 和 `resume-latex.zip`，PDF 需要 XeLaTeX 与现有模板依赖 |
| `--format both` | Word、PDF 和 LaTeX 源码 ZIP |
| `--format latex` | `resume-latex.zip`，无需 XeLaTeX 或 `python-docx` |

产物默认写入 `build/personal/` 下的新目录，命令会打印实际路径。也可以用 `--out-dir` 指定一个空目录。PDF 编译失败时，脚本会保留已生成的 Word 文件和 LaTeX 源码 ZIP，并在可用时打印编译日志的路径。PDF 所需的字体和宏包见 [README 的本地编译说明](../README.md#本地编译xelatex)。

### JSON 字段

参照 [虚构资料示例](../examples/resume-data.json) 填写 UTF-8 JSON，字段内容使用纯文本。`name` 和包含内容的 `sections` 必填。板块、条目和要点按文件中的顺序输出。

| 字段 | 格式及用途 |
| --- | --- |
| `name` | 姓名 |
| `contact` | 可省略。包含 `phone`、`email`、`city`、`github`（用户名）、`website`（完整 HTTP 或 HTTPS 网址）、`website_label`（自定义显示文字）。长网址默认显示域名，链接指向完整网址。 |
| `photo` | 可省略。填写相对于 JSON 文件的 JPG、JPEG 或 PNG 路径，例如 `photo.jpg` 或 `images/photo.png`。 |
| `sections` | 板块数组。每个板块包含 `title` 和 `entries`。 |
| `entries` | 条目数组，可填写 `title`、`date`、`tools`、`role`、`lines`（正文段落数组）和 `bullets`（要点数组）。要点用 `text` 写内容，`label` 可选，用于加粗开头的短标签。 |

`entries` 内的 `title` 通常填写一段文字。需要分别设置学校、专业或岗位字形时，也可按示例填写数组。每段包含 `text`，`style` 可选 `normal`（常规）、`bold`（强调）或 `italic`（斜体）。中文在两种格式中分别用宋体、黑体和楷体表现这三种层级。

个人 JSON 和照片可保存在已被 Git 忽略的 `build/personal/`。往 AI 或 Overleaf 上传前，先检查哪些联系方式和照片适合分享。生成的源码 ZIP 含简历正文和选用的照片。
