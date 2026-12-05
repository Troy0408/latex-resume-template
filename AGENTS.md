# 简历生成指引

从 [AI 使用指南](docs/ai-guide.md) 了解完整流程和输入字段。以 [虚构资料示例](examples/resume-data.json) 为 JSON 结构参考。

1. 先读取用户已提供的简历、笔记或其他材料。集中询问投递场景、需要 Word / LaTeX PDF / 两者，以及会影响内容的缺项。已有明确答案的字段直接使用。
2. 按投递场景排序板块，用可核实的经历和成果写要点。缺失或有冲突的事实先请用户核对，允许跳过照片、联系方式、日期、GPA 和量化成果。保留用户提供的专名、日期和数量，勿将示例事实混入个人简历。将整理稿交给用户核对。
3. 确认后，可先运行 `python scripts/cli.py doctor` 检查本地环境（缺少 `python-docx` 时按 [requirements.txt](requirements.txt) 安装：`python -m pip install -r requirements.txt`）。把个人 JSON 和用户选用的照片放进 Git 忽略的 `build/personal/`，保持照片路径相对于 JSON；跳过照片时省略 `photo` 字段。通过 `python scripts/build_resume.py <JSON> --format docx|pdf|both|latex` 生成所需文件，个人生成流程使用单独的产物目录，保留仓库里的示例和 LaTeX 底稿。
4. 检查最新产物的姓名、联系方式、板块、日期和链接。能渲染时，同时检查页数、排版和中文显示。超页时先精简次要内容。按实际生成情况给出文件链接。缺少 XeLaTeX 时，提供生成的 Overleaf 源码 ZIP 和导入步骤。只能聊天时，提供可复制到 Word 模板的定稿。

个人资料、照片、生成产物和源码包仅交给用户核对。提交到 Git、上传到第三方或公开分享前须有用户授权。
