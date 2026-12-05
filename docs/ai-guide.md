# 用 AI 生成简历

你可以先把旧简历、项目笔记或课程实验记录交给 AI，由 AI 整理结构、核对重点，再生成或粘贴进本仓库的 Word / LaTeX 简历模板。请按自己使用的工具选择下方对应路线：

- **路线 1（最简单，无需装软件）**：使用 **豆包 / Kimi / DeepSeek / ChatGPT 等网页聊天 AI**，整理完直接复制进 [Word 模板](../examples/resume.docx?raw=true) 导出 PDF。
- **路线 2（自动出文件）**：使用 **Cursor / Claude Code / Codex / Antigravity 等本地 AI 工具**，在仓库目录内自动生成 Word、LaTeX PDF 或 Overleaf 源码 ZIP。

## 开始前：1 分钟准备材料与隐私自查

发送给 AI 前，先花 1 分钟理清以下 4 项材料（缺哪项都可以直接告诉 AI 跳过）：

1. **投递目标**：校招 / 暑期实习 / 导师课题组与保研 / 学院学生部门（决定板块先后顺序）。
2. **教育信息**：学校、学院、专业、在读起止时间，以及 GPA 与专业排名（成绩不占优势可跳过）、3～5 门核心课程。
3. **主要经历**：2～3 段实习、项目、竞赛或课程设计（尽量写清自己负责的模块、所用工具与可核实的成果）。
4. **联系方式（可选）**：城市、邮箱、手机号、GitHub 或个人主页。

> [!TIP]
> **隐私自查**：向公网网页 AI 发送资料前，建议先**隐藏真实手机号**（例如写成 `1XX-XXXX-XXXX`）并**不要上传个人证件照**；等拿到最终 Word 或源码包后，再自己在本地补填手机号和照片。

---

## 路线 1：网页聊天 AI（豆包 / Kimi / DeepSeek / ChatGPT）

**不需要懂 JSON、Python 或 LaTeX。** 你只需要把自己的经历文字直接发给网页 AI（也可以顺便下载 [Word 模板](../examples/resume.docx?raw=true) 一并上传作为版式参考），再发送下面这段提示词：

```text
请帮我按“单页中文技术简历”的结构整理个人简历，用来填入我本地的 Word / WPS 简历模板。

工作流程请严格按以下 3 步进行：
1. 先阅读我下面提供的旧简历或零散经历，不要追问我已经写明的信息；如果缺少投递目标（校招 / 实习 / 课题组 / 学生部门）或影响定稿的关键事实，请一次性集中问我（照片和联系方式我可以跳过）。
2. 绝对不要编造任何公司名、项目名称、日期、GPA、成绩排名或量化数字；我没给的数据请留空或标注“请核对”。
3. 先给我一版完整的中文简历初稿核对。等我确认内容无误后，再输出一版“可直接逐段复制粘贴到 Word 模板”的定稿：
   - 按我的投递目标自动排好板块顺序（如教育背景、实习经历、项目经历、专业技能、课程设计、荣誉奖项、校园/科研经历）；
   - 每个项目保留“标题 | 起止日期”“工具 / 个人分工”“简短背景（可选）”“2～3 条核心要点（短标签 + 具体做法与结果）”；
   - 全文总字数控制在 A4 单页可舒适排下的篇幅内，语言简练、突出个人分工和可验证结果。
```

拿到 AI 的最终定稿后，按以下 3 步导出：

1. 下载并打开 [Word 模板](../examples/resume.docx?raw=true)（Microsoft Word 与 WPS Office 均可）。
2. **在原段落内选中示例文字后粘贴（选择「只保留文本」或「匹配目标格式」）**，这样可以保留标题图标、右对齐日期和彩色项目符号；多余板块整段删去，证件照可右键 **更改图片** 或选中按 **Delete** 删除。
3. 通过 **文件 → 另存为 → PDF**（WPS 为 **导出为 PDF**）导出后，务必打开检查是否保持 **1 页**。

---

## 路线 2：本地 AI 编程工具（Cursor / Claude Code / Codex / Antigravity）

如果你在本地电脑打开了本仓库，可以直接把下方的提示词连同你的简历草稿发给 AI 工具，它会自动读取 [AGENTS.md](../AGENTS.md) 和本指南并调用生成脚本出图出表：

```text
请用这个仓库的模板帮我做简历。先读仓库里的 AGENTS.md 和 docs/ai-guide.md，以及我提供的资料。已有信息直接使用，集中问我投递场景、输出格式（Word、LaTeX PDF 或两者）和会影响定稿的缺项。照片和联系方式我可以跳过。

按目标调整板块顺序和要点，保留我提供的事实。缺少或相互冲突的日期、成绩、数据和个人分工，请问我或省略。先给我看简历文字，等我确认后，再按 examples/resume-data.json 的结构整理资料写入 build/personal/，并运行 scripts/build_resume.py 生成产物，检查页数与排版后给我文件链接。

如果环境中缺少 python-docx，可提示我或执行 python -m pip install -r requirements.txt；如果没有 XeLaTeX，请给我已生成的 Word 文件和可上传 Overleaf 的 resume-latex.zip。
```

### 根据本地环境获取文件

| 你的环境 | 怎么拿到文件 |
| --- | --- |
| AI 可运行 Python 且本地已装 XeLaTeX | 选择 `--format both` / `docx` / `pdf`，AI 核对后直接交付 `.docx` 与 `.pdf` |
| AI 可运行 Python，但本地没有 XeLaTeX | 选择 Word，或请 AI 生成 `resume-latex.zip`；随后在 Overleaf 选择 **New Project → Upload Project** 上传 ZIP，确认 **Main document** 为 `resume-zh_CN.tex`、**Compiler** 设为 **XeLaTeX**，点击 **Recompile** 下载 PDF |

---

## 进阶：手动运行生成脚本与 JSON 字段说明

如果希望自己填写结构化数据并用脚本批量输出 Word / LaTeX / PDF，请从仓库根目录执行（需 Python 3.10 或更新版本；如系统使用 `python3` 或 `py -3`，替换命令中的 `python` 即可）：

1. 检查本地环境并安装 Word 生成依赖：

```sh
python scripts/cli.py doctor
python -m pip install -r requirements.txt
```

2. 把 [虚构资料示例](../examples/resume-data.json) 复制到 `build/personal/` 并替换为自己的资料（将 `photo` 改为相对于 JSON 的照片路径，不用照片时删除该字段），然后执行：

```sh
python scripts/build_resume.py build/personal/my-resume.json --format docx
```

| 格式参数 | 输出 |
| --- | --- |
| `--format docx`（默认） | `resume.docx`，无需 Word 或 TeX |
| `--format pdf` | `resume.pdf` 和 `resume-latex.zip`，PDF 需要 XeLaTeX 与现有模板依赖 |
| `--format both` | Word、PDF 和 LaTeX 源码 ZIP |
| `--format latex` | `resume-latex.zip`，无需 XeLaTeX 或 `python-docx` |

产物默认写入 `build/personal/` 下的新目录，命令会打印实际路径；也可以用 `--out-dir` 指定一个空目录。PDF 编译失败时，脚本会保留已生成的 Word 文件和 LaTeX 源码 ZIP，并打印编译日志路径。PDF 所需的字体和宏包见 [README 的本地编译说明](../README.md#本地编译)。

### JSON 字段参考

参照 [虚构资料示例](../examples/resume-data.json) 填写 UTF-8 JSON，字段内容使用纯文本。`name` 和包含内容的 `sections` 必填，板块、条目和要点按文件中的顺序输出。

| 字段 | 格式及用途 |
| --- | --- |
| `name` | 姓名 |
| `contact` | 可省略。包含 `phone`、`email`、`city`、`github`（用户名）、`website`（完整 HTTP 或 HTTPS 网址）、`website_label`（自定义显示文字）。长网址默认显示域名，链接指向完整网址。 |
| `photo` | 可省略。填写相对于 JSON 文件的 JPG、JPEG 或 PNG 路径，例如 `photo.jpg` 或 `images/photo.png`。 |
| `sections` | 板块数组。每个板块包含 `title` 和 `entries`。 |
| `entries` | 条目数组，可填写 `title`、`date`、`tools`、`role`、`lines`（正文段落数组）和 `bullets`（要点数组）。要点用 `text` 写内容，`label` 可选，用于加粗开头的短标签。 |

`entries` 内的 `title` 通常填写一段文字。需要分别设置学校、专业或岗位字形时，也可按示例填写数组。每段包含 `text`，`style` 可选 `normal`（常规）、`bold`（强调）或 `italic`（斜体）。中文在两种格式中分别用宋体、黑体和楷体表现这三种层级。

个人 JSON 和照片可保存在已被 Git 忽略的 `build/personal/`。往 AI 或 Overleaf 上传前，先检查哪些联系方式和照片适合分享。生成的源码 ZIP 含简历正文和选用的照片。
