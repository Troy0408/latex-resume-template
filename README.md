# 广东工业大学集成电路学院简历模板（Word 与 XeLaTeX）

[![Build Status](https://github.com/Troy0408/latex-resume-template/actions/workflows/example.yml/badge.svg)](https://github.com/Troy0408/latex-resume-template/actions/workflows/example.yml)
[![License: MIT](https://img.shields.io/github/license/Troy0408/latex-resume-template)](LICENSE)
![XeLaTeX](https://img.shields.io/badge/Engine-XeLaTeX-2B579A)
[![Overleaf Ready](https://img.shields.io/badge/Overleaf-Ready-47A141)](#overleaf-在线编辑)

面向**广东工业大学集成电路学院**学生设计的单页 A4 简历模板，适用于校招、实习、课题组面试和学生组织纳新，其他工科专业也可使用。提供 **Word / WPS 直接编辑**、**AI 问答生成**与 **Overleaf / XeLaTeX 编译**三种方式，示例内容为广工集成电路学院本科生的虚构资料。

| <a href="examples/resume.pdf"><img src="images/preview.png" alt="广东工业大学集成电路学院单页中文技术简历预览，个人信息右侧为灰色可选证件照示意图" width="660" /></a> |
| :---: |

[一键下载示例 PDF](https://github.com/Troy0408/latex-resume-template/releases/latest/download/resume-example.pdf)（[仓库直链](examples/resume.pdf)） · [全部发行版（Releases）](https://github.com/Troy0408/latex-resume-template/releases) · 个人基本信息**不内置「求职意向」**，同一份底稿可灵活投递校招、实习或校内部门；右上角灰色「可选证件照」仅用于展示版式，不放照片时自动收起。示例中的姓名、GPA、公司、项目及奖项均为虚构。

## 快速开始

根据你手头的工具，30 秒选择最省事的方式：

| 你的需求 | 推荐入口 | 直接行动 |
| --- | --- | --- |
| **零配置最省事，会用 Word / WPS 就行** | [Word 与 WPS 直接编辑](#word-与-wps-直接编辑) | [一键下载 Word 模板](https://github.com/Troy0408/latex-resume-template/releases/latest/download/resume-word-template.docx)（[仓库直链备用](examples/resume.docx?raw=true)） |
| **只有旧简历或零散经历，想让 AI 帮忙梳理** | [AI 问答生成](#ai-问答生成) | 打开 [AI 使用指南](docs/ai-guide.md)（支持豆包 / Kimi / DeepSeek / ChatGPT 与本地 AI 工具） |
| **追求标准 LaTeX 排版，不想装本地环境** | [Overleaf 在线编辑](#overleaf-在线编辑) | [在 Overleaf 中一键打开（已预设 XeLaTeX）](https://www.overleaf.com/docs?snip_uri=https://github.com/Troy0408/latex-resume-template/releases/latest/download/resume-overleaf.zip&engine=xelatex) · [下载极简源码包](https://github.com/Troy0408/latex-resume-template/releases/latest/download/resume-overleaf.zip) |
| **已有本地 TeX 环境，或想通过命令行管理** | [本地编译](#本地编译) | `python scripts/cli.py doctor` 与 `python scripts/cli.py compile` |

> [!TIP]
> 如果仓库尚未发布首个 Release 标签，上方「仓库直链备用」与 `Code → Download ZIP` 均立即可用。

### Word 与 WPS 直接编辑

适合希望下载即改、无需接触任何代码或 LaTeX 的同学，同时兼容 **Microsoft Word** 与 **WPS Office**：

1. **下载模板**：点击 [一键下载 Word 模板](https://github.com/Troy0408/latex-resume-template/releases/latest/download/resume-word-template.docx)（或 [仓库直链备用](examples/resume.docx?raw=true)）。
2. **原地替换文字**：尽量直接在原段落和原列表项中选中示例文字替换，不要整段删掉重建，这样可以完整保留标题图标、右对齐日期制表位和彩色列表圆点；不需要的板块整段删除即可。
3. **处理证件照**：
   - **需要证件照**：右键点击右上角灰色示意图 → 选择 **更改图片**（Word 与 WPS 操作一致）。
   - **不用证件照**：单击选中灰色示意图后按 **Delete** 删除。
4. **导出并核对 PDF**：
   - **Microsoft Word**：**文件 → 另存为 → PDF**（或 **导出 → 创建 PDF**）。
   - **WPS Office**：**文件 → 导出为 PDF**。
   - **导出后必查**：打开生成的 PDF 检查是否仍保持 **1 页**。在 macOS 或未安装 Windows 常见字体（宋体、黑体、楷体）的 WPS 环境下，系统替代字体可能使行宽略微变大；若不小心溢出到第 2 页 1～2 行，可精简一句次要描述，或微调页边距与段后间距。

### AI 问答生成

如果你只有零散的项目笔记、旧简历或课程报告，推荐先看 [AI 使用指南](docs/ai-guide.md)，内含两套开箱即用的提示词：

- **网页聊天 AI（豆包 / Kimi / DeepSeek / ChatGPT）**：无需安装软件、无需理解 JSON 或 Python，复制专用提示词并贴入你的经历，AI 核对后输出可逐段粘贴到 Word / WPS 模板的定稿。
- **本地 AI 工具（Cursor / Claude Code / Codex / Antigravity 等）**：在仓库目录内读取 `AGENTS.md` 和 `docs/ai-guide.md`，核对内容后自动运行 `scripts/build_resume.py` 生成 `.docx`、`.pdf` 或 Overleaf 源码包。

### Overleaf 在线编辑

#### 方式 A：一键打开 Overleaf（推荐）

直接点击 **[在 Overleaf 中一键打开（已预设 XeLaTeX）](https://www.overleaf.com/docs?snip_uri=https://github.com/Troy0408/latex-resume-template/releases/latest/download/resume-overleaf.zip&engine=xelatex)**，登录后会自动导入极简源码包并预设 `XeLaTeX` 编译器，随后只需修改 `resume-zh_CN.tex`（个人信息与照片开关）和 `texs/sections.tex`（正文经历），点击 **Recompile** 即可下载 PDF。

#### 方式 B：手动上传极简源码包

1. 下载 [resume-overleaf.zip](https://github.com/Troy0408/latex-resume-template/releases/latest/download/resume-overleaf.zip)（仅包含编译必需的 `.tex`/`.cls` 文件与 `images/README.txt`；若尚未发布 Release，也可点击仓库右上角 **Code → Download ZIP**）。
2. 在 Overleaf 中选择 **New Project → Upload Project** 上传 ZIP。
3. 打开左上角 **Menu**：确认 **Main document** 为 `resume-zh_CN.tex`，并将 **Compiler** 切换为 **XeLaTeX**，TeX Live 版本选择包含 `fontawesome6` 的较新版本（参考 [Overleaf 编译设置文档](https://docs.overleaf.com/getting-started/recompiling-your-project/selecting-a-tex-live-version-and-latex-compiler)）。
4. 如需证件照，将个人照片上传到 `images/` 目录并命名为 `photo.jpg`、`photo.jpeg` 或 `photo.png`；不用照片时无需上传任何图片，直接编译会自动收起照片栏。

#### 方式 C：使用 GitHub `Use this template` 私有保管（推荐长期维护）

如果你打算在 GitHub 上长期保存自己的简历源码并与 Overleaf / 本地同步，请按以下步骤创建**私有仓库**，避免个人隐私泄露：

1. 点击本仓库右上角绿色按钮 **Use this template → Create a new repository**。
2. 填写自己的仓库名（例如 `my-resume`）。
3. **关键一步：在 Visibility 处务必勾选 `Private`（私有）**，不要选 `Public`——公开仓库会把你的手机号、邮箱和证件照暴露在互联网及搜索引擎中。
4. 创建完成后，即可在 Overleaf 中通过 GitHub 关联导入，或 `git clone` 到本地修改 `resume-zh_CN.tex` 与 `texs/sections.tex`。

<details>
<summary>Overleaf 常见报错速查表（点击展开）</summary>

| 报错现象 | 原因 | 解决方法 |
| --- | --- | --- |
| 提示 `Please compile this template with XeLaTeX` 或 `fontspec` / `xeCJK` 报错 | 编译器误选为 `pdfLaTeX` | 点击左上角 **Menu → Compiler**，切换为 **XeLaTeX** 后点击 **Recompile** |
| 提示 `File 'fontawesome6.sty' not found` | Overleaf 项目选择了过旧的 TeX Live 版本 | 在 **Menu → TeX Live version** 中选择较新的 TeX Live 版本（如 2023 及以上） |
| 上传了照片但右侧没有显示，或仍无法识别 | 文件名/路径不对，或被设为了 `\showphotofalse` | 确认文件位于 `images/photo.jpg`（或 `.jpeg` / `.png`），且 `resume-zh_CN.tex` 中为 `\showphototrue` |
| 编译报 `Missing $ inserted` / 某行后半段变成注释 | 正文、邮箱或 GitHub 用户名中包含未转义的 `%`、`_`、`&`、`#` | 分别转义为 `\%`、`\_`、`\&`、`\#`（例如 `前 15\%`、`Troy\_0408`） |

</details>

### 本地编译

仓库提供零外部依赖的跨平台脚本 `scripts/cli.py`，在 **Windows / macOS / Linux** 上使用相同的短命令即可检查环境、编译和清理（在仓库根目录执行）：

```sh
python scripts/cli.py doctor        # 检查 Python、python-docx、XeLaTeX 与 Poppler 环境
python scripts/cli.py compile       # 使用 XeLaTeX 编译生成 build/resume.pdf
python scripts/cli.py clean         # 清理编译缓存（保留 build/personal/ 个人资料）
python scripts/cli.py overleaf-zip  # 打包极简 Overleaf 源码包到 build/resume-overleaf.zip
```

> 若系统通过 `python3` 或 `py -3` 启动 Python，替换命令中的 `python` 即可。生成个人 Word 版需额外安装 `python-docx`：`python -m pip install -r requirements.txt`。

<details>
<summary>展开查看：Makefile、原始 latexmk 命令、TeX Live 依赖与 VS Code 配置</summary>

- **Linux / macOS（GNU Make + `latexmk`）**：

```sh
make               # 等同于 make zh_CN，输出 build/resume.pdf
make clean         # 清理编译缓存与 build/resume.pdf
make overleaf-zip  # 打包 build/resume-overleaf.zip
make doctor        # 检查本地环境
```

- **Windows（PowerShell 原生 `latexmk` 命令）**：

```powershell
latexmk -g -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build -jobname=resume resume-zh_CN.tex
```

- **VS Code 用户**：安装 **LaTeX Workshop** 插件后打开 `resume-zh_CN.tex`（首行已带 `% !TeX program = xelatex` 魔法注释），即可直接一键编译预览。
- **TeX 依赖清单**：已在 Windows（TeX Live 2026）与 Linux 容器（TeX Live 2025）下验证。完整版 TeX Live 已包含全部依赖；精简安装需具备 `iftex`、`fontspec`、`xeCJK`、`fontawesome6`、`graphicx`、`geometry`、`xcolor`、`titlesec`、`enumitem`、`hyperref`、`bookmark`、`accsupp` 及下方[授权与字体](#授权与字体)所列字体。使用 `-g` 参数会强制重新检查可选照片，新增、删除或替换证件照时也会立即刷新输出。

</details>

## 模板特点与多场景建议

- **多场景通用，不预设「求职意向」**：页眉仅保留姓名、联系方式、GitHub / 个人主页与可选证件照，避免把岗位名称写死在个人信息栏，方便一套模板同时应对校招、实习、实验室与学生部门面试。
- **贴合广工集成电路学院示例**：默认示例采用广工集成电路学院（`5.0` 制 GPA、学院专业课程、集创赛与芯片设计/验证项目）常见结构；`texs/sections.tex` 末尾还预置了**校园经历、科研经历、技术作品、个人总结**注释模板，按场景取消注释即可替换。
- **开箱即用，免装商业字体**：直接调用 TeX Live 内置的 Fandol 中文字体、TeX Gyre Termes 西文字体与 Font Awesome 6 图标，Overleaf 与本地环境一致。
- **证件照与联系方式自适应**：放入 `images/photo.jpg` / `.jpeg` / `.png` 自动切换带照片页眉（右对齐等比缩放、不裁剪），未放照片或设为 `\showphotofalse` 时自动收起；联系方式留空或误留空格均不显示、不留多余分隔符；`.gitignore` 默认忽略个人照片文件。
- **可检索 PDF 与工程化校验**：主配置、版式类、页眉、正文与字体分文件维护，保留文本与超链接，并通过 GitHub Actions 持续验证单页输出、排版零溢出、引擎防踩坑拦截、极简 Overleaf 包与中文文本提取。

模板不限定板块顺序，建议根据当前面试对象调整 `texs/sections.tex`（或 Word 中的板块顺序）与内容侧重：

| 投递场景 | 推荐板块顺序 | 填写重点与调整建议 |
| --- | --- | --- |
| **毕业生校招 / 秋招春招** | 教育背景 → 实习经历 → 项目经历 → 专业技能 → 课程设计 / 荣誉奖项 | 突出实习产出、芯片/系统流片或仿真项目与工具链；岗位名称可通过 PDF 文件名与靠前项目体现 |
| **在校生找实习** | 教育背景 → 项目经历 → 专业技能 → 课程设计 / 校园经历 → 荣誉奖项 | 尚无企业实习时直接删去「实习经历」，将课程项目、集创赛/电赛或实训项目提至最前 |
| **面试导师课题组 / 保研** | 教育背景 → 科研经历 → 项目经历 → 专业技能 → 荣誉奖项 | 重点写 GPA、专业排名与核心课程成绩，启用文末「科研经历」替换「实习经历」，突出实验复现与文献调研能力 |
| **面试学院部门 / 学生组织** | 教育背景 → 校园经历 → 个人总结 / 项目经历 → 专业技能 → 荣誉奖项 | 启用文末「校园经历」与「个人总结」，精简纯硬件技术细节，突出活动组织、文档排版与跨团队沟通经历 |

> **集成电路学院常见细分方向参考**：
> - **数字 IC 设计 / 验证**：重点保留 Verilog / SystemVerilog、RISC-V、FIFO、Verilator / VCS / Verdi、UVM、Python / Makefile。
> - **模拟 / 射频 IC 设计**：课程可写「模拟集成电路设计、射频集成电路」，工具可写 Cadence Virtuoso、Spectre、HSPICE、ADS，项目侧重运放、LDO、Bandgap、PLL 版图与前后仿真指标。
> - **微电子器件与工艺**：课程可写「半导体物理、半导体器件物理、集成电路工艺原理」，工具可写 Sentaurus TCAD、Silvaco、Origin、SEM/AFM 实验数据分析。
> - **嵌入式 / FPGA**：课程可写「微机原理、嵌入式系统、FPGA 系统设计」，工具可写 C/C++、STM32、Vivado / Quartus、AXI/UART/SPI 外设驱动。

## 填写与自定义

### 1. 个人信息与证件照（`resume-zh_CN.tex`）

| 参数 / 命令 | 说明 | 默认值 |
| --- | --- | --- |
| `\resumename` | 姓名（同步写入 PDF 作者元数据） | `林知远` |
| `\resumeaddress` | 所在城市或期望地点 | `广州` |
| `\resumephone` | 手机号，留空或删除则不显示 | `1XX-XXXX-XXXX` |
| `\resumeemail` | 邮箱（自动生成 `mailto:` 链接） | `lin.zhiyuan@example.com` |
| `\githubuser` | GitHub 用户名（自动生成 `github.com/用户名`） | 空（不显示） |
| `\resumewebsite` | 个人主页或作品集完整链接（如 `https://...`） | 空（不显示） |
| `\resumewebsitetext` | 可选，自定义个人主页显示文本（不填则显示原链接） | 未定义（显示完整链接） |
| `\showphototrue` / `\showphotofalse` | 控制是否启用页眉右侧证件照 | `\showphototrue` |
| `\photopath` | 证件照路径前缀（不含扩展名） | `images/photo` |
| `\photowidth` / `\photoheight` | 照片展示区域宽高 | `2.25cm` × `3cm` |

将证件照保存为 `images/photo.jpg`、`images/photo.jpeg` 或 `images/photo.png` 后重新编译即可；同名时查找优先级为 `.jpg` > `.jpeg` > `.png`。照片会在 **22.5 × 30 mm** 区域内靠右对齐并等比缩放、完整保留原图、不裁剪。未放置照片或设为 `\showphotofalse` 时，页眉自动收起照片栏。

### 2. 正文内容与常用命令（`texs/sections.tex`）

| 命令 / 环境 | 作用 | 示例 |
| --- | --- | --- |
| `\sectionTitle{模块名}{图标}` | 带 Font Awesome 图标的模块标题与通栏细线 | `\sectionTitle{项目经历}{\faUsers}` |
| `\datedsubsection{标题}{日期}` | 左侧正文标题 + 右侧灰字日期 | `\datedsubsection{\textbf{项目名}}{2026.03 -- 2026.06}` |
| `\datedline{内容}{日期}` | 单行左右对齐条目，适合荣誉奖项 | `\datedline{广东工业大学学业优秀奖学金}{2025.10}` |
| `\role{技术关键词}{分工或角色}` | 标题下方的斜体技术栈与个人分工行 | `\role{Verilog / Verilator}{RTL 与验证}` |
| `\normalline{文字}` | 普通无圆点段落行 | `\normalline{专业方向：数字集成电路设计}` |
| `\texthl{重点词}` | 使用主题色加粗突出关键字 | `\texthl{RTL 设计}` |
| `skilllist` | 技能清单列表环境 | `\begin{skilllist} ... \end{skilllist}` |

默认一页包含**教育背景、实习经历、项目经历、专业技能、课程设计、荣誉奖项**。每个板块从 `\sectionTitle` 开始，可整段移动或删除；文件末尾还预置了**校园经历、科研经历、技术作品、个人总结**的注释示例，按实际投递需求取消注释即可使用。

<details>
<summary>常用板块图标速查（Font Awesome 6）</summary>

| 图标命令 | 适用板块 | 图标命令 | 适用板块 |
| --- | --- | --- | --- |
| `\faGraduationCap` | 教育背景 | `\faMicroscope` | 科研经历 / 实验室 |
| `\faBriefcase` | 实习经历 / 工作经历 | `\faAward` / `\faTrophy` | 荣誉奖项 / 竞赛 |
| `\faUsers` | 项目经历（团队） | `\faPeopleGroup` | 校园经历 / 学生部门 |
| `\faMicrochip` | 芯片 / 硬件项目 | `\faFolderOpen` | 技术作品 / 开源项目 |
| `\faGears` / `\faCode` | 专业技能 | `\faUser` | 个人总结 |
| `\faFlask` | 课程设计 / 实验 | `\faBook` | 论文发表 / 主修课程 |

</details>

### 3. 外观与版式调整

- **配色**：在 `resume-zh_CN.tex` 修改 `\definecolor{fgcolor}{HTML}{2B579A}` 调整姓名、模块标题、分隔细线与列表圆点颜色；修改 `secondary` 调整联系方式、日期与技术关键词的深灰色。常用克制主题色参考：默认深蓝 `#2B579A`、沉稳藏青 `#1F3A5F`、科技深灰 `#334155`。
- **页边距**：在 `resume-zh_CN.tex` 修改 `\geometry{a4paper,...}`。
- **字号与间距**：可在 `resume.cls` 调整。正文为 `10pt`（行距倍数 `1.14`），板块标题为 `13pt`，条目标题为 `11.5pt`，两级标题前后留白分别为 `8pt / 5pt` 与 `7pt / 3pt`；普通列表与技能列表上下各留 `3pt`，相邻要点间隔 `2pt`。

## 实用建议与常见问题

- **投递时的 PDF 文件命名建议**：模板不在基本信息中写「求职意向」，建议通过文件名直接点明学校与目标岗位/部门，例如：`张三-广东工业大学-数字IC验证工程师.pdf`、`张三-广工集成电路学院-暑期实习.pdf` 或 `张三-学术部干事面试简历.pdf`。
- **正文中包含 `%`、`_`、`&`、`#` 导致报错或截断**：在 LaTeX 中需分别转义为 `\%`、`\_`、`\&`、`\#`（例如 `专业前 15\%`、以及含下划线的邮箱或 GitHub 用户名中的 `\_`）。
- **内容略微超出单页**：优先精简非目标场景相关的描述；若仅超出 1～2 行，可适度减小 `resume-zh_CN.tex` 中 `\geometry` 的上下边距，或在 `resume.cls` 中微调 `\linespread`、`\titlespacing*` 与 `itemize` 的 `itemsep`。
- **更换其他中文字体**：在 `stys/fonts.tex` 中修改 `\setCJKmainfont`；如改用商业或第三方字体，请按该字体的许可核对 PDF 嵌入与再分发条件。

## 目录结构

```text
latex-resume-template/
├── resume-zh_CN.tex                # 主文件：个人信息、颜色、边距与照片开关
├── resume.cls                      # 版式类：XeLaTeX 引擎检查、标题层级、列表样式与联系方式
├── texs/
│   ├── header_with_photo.tex       # 页眉布局与可选证件照
│   └── sections.tex                # 教育背景、实习/项目、技能与多场景可选模块
├── stys/
│   └── fonts.tex                   # 中西文字体与实际文本映射设置
├── examples/
│   ├── preview.tex                 # 带灰色证件照示意图的展示入口
│   ├── resume-data.json            # AI 与生成脚本使用的虚构资料
│   ├── resume.docx                 # 可编辑 Word 模板
│   └── resume.pdf                  # 展示版 PDF
├── docs/ai-guide.md                # AI 双路径使用指南、提示词与 JSON 字段说明
├── scripts/
│   ├── cli.py                      # 跨平台短命令入口（doctor / compile / clean / overleaf-zip / preview）
│   ├── build_resume.py             # 共用生成入口（Word / PDF / Overleaf ZIP）
│   └── resume_word.py              # Word 排版渲染
├── requirements.txt                # Word 生成脚本依赖（python-docx）
├── AGENTS.md                       # 项目内 AI 操作指引
├── images/
│   ├── preview.png                 # README 展示用的示例预览图
│   ├── photo-placeholder.png       # PDF 展示版与 Word 模板的可选证件照示意图
│   ├── word-icons/                 # Word 内嵌图标
│   └── photo.{jpg,jpeg,png}        # 个人证件照放置位置（已加入 .gitignore）
├── build/                          # 编译产物与个人资料目录（已加入 .gitignore）
├── .github/workflows/
│   ├── example.yml                 # GitHub Actions 持续验证（CLI / LaTeX / 引擎拦截 / 文本检查）
│   └── release.yml                 # GitHub Releases 自动打包与发布（Word / PDF / Overleaf ZIP）
├── Makefile                        # 本地编译、打包与清理快捷命令
├── .editorconfig                   # 编辑器编码与缩进规范
├── .gitattributes                  # 跨平台换行符与二进制文件规范
├── .gitignore                      # 忽略编译产物、系统缓存与个人照片
├── README.md
└── LICENSE
```

## 维护、预览更新与发版

更新示例文件时，请同步维护 `examples/resume-data.json` 与 LaTeX 样例，然后运行统一预览命令刷新展示产物：

```sh
python scripts/cli.py preview --with-docx   # 刷新 examples/resume.pdf、images/preview.png 与 examples/resume.docx
python scripts/cli.py overleaf-zip          # 本地试打 Overleaf 极简源码包
```

发布新版 Release 时，推送语义化版本标签即可由 [.github/workflows/release.yml](.github/workflows/release.yml) 自动校验并上传三大件（`resume-word-template.docx`、`resume-example.pdf`、`resume-overleaf.zip`）：

```sh
git tag v1.0.0
git push origin v1.0.0
```

> 在 GitHub Actions 页面也可手动触发 **Release resume assets**（`workflow_dispatch`）先行试跑并校验产物，不会直接发布 Release。

<details>
<summary>展开查看：手动刷新示例、文本检查与 CI 检查说明</summary>

展示入口 `examples/preview.tex` 复用主文件的内容与样式，指定 `images/photo-placeholder.png` 为示意图。

- **Linux / macOS**：执行 `make preview` 可自动重新编译展示版、更新 `examples/resume.pdf` 并生成 `images/preview.png`。
- **Windows（PowerShell）**：

```powershell
latexmk -g -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build -jobname=preview examples/preview.tex
Copy-Item build/preview.pdf examples/resume.pdf -Force
pdftoppm -singlefile -r 144 -png build/preview.pdf images/preview
pdftotext -layout -enc UTF-8 build/preview.pdf -
```

- **手动文本检查**（需安装 Poppler 与 Adobe-GB1 字符映射数据 `poppler-data`，否则部分环境下中文渲染或提取会缺失）：

```sh
pdftotext -layout -enc UTF-8 build/preview.pdf -
```

仓库的 GitHub Actions（[.github/workflows/example.yml](.github/workflows/example.yml)）会在每次推送或 PR 时运行 CLI 与 Word 冒烟检查、编译无照片默认样例、带人物框展示版、带照片与自定义主页用例及极简 Overleaf 包独立编译，验证 `pdfLaTeX` 防踩坑拦截、单页限制、嵌入图片数量、广工示例关键文本与「求职意向」移除回归，并检查编译日志无 `Overfull` 与缺字警告。

</details>

## 来源与致谢

基于 [luooofan/resume](https://github.com/luooofan/resume/tree/874173fdf343941169e7f673f4344c075fc85422) 的 `zh_CN` 分支精简重构，早期灵感源自 [billryan/resume](https://github.com/billryan/resume)。本仓库保留了 `default` 样式的深蓝色标题与通栏细线、字号层级、左右页边距及右对齐日期，移除了多套冗余样式、原示例资料与随仓库打包的字体文件，改为照片与无照片模式共用同一份正文，并直接调用 TeX 发行版内置字体与图标宏包。

## 授权与字体

模板源码沿用上游 MIT 许可证，原始许可文本见 [LICENSE](LICENSE)。仓库使用 TeX 发行版安装的开源字体；各字体与宏包的授权如下：

| 用途 | 字体 / 宏包 | 授权 |
| --- | --- | --- |
| 中文正文、标题、斜体 | Fandol 宋、黑、楷 | GPL，附字体例外（见 [Fandol 说明](https://mirrors.ctan.org/fonts/fandol/README)） |
| 西文与数字 | TeX Gyre Termes | [GUST Font License](https://ctan.org/pkg/tex-gyre) |
| 标题与联系方式图标 | Font Awesome 6 Free | 字体为 SIL OFL 1.1，LaTeX 宏包为 LPPL 1.3c（见 [fontawesome6 说明](https://ctan.org/pkg/fontawesome6)） |
| Word 内嵌图标 | 由 Font Awesome 6 Free 字体导出的 PNG | 源字体为 SIL OFL 1.1，见 [Font Awesome Free 授权](https://fontawesome.com/license/free) |

上游默认使用 Adobe 中文字体并随仓库分发图标字体文件；本版通过 `stys/fonts.tex` 保留宋体正文、黑体强调、楷体专业与学历的分工，直接调用发行版中的字体与图标宏包。自选其他字体时，请按该字体的许可核对 PDF 嵌入与字体文件再分发条件。
