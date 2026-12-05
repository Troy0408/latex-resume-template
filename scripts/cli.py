"""Cross-platform helper CLI for compiling, checking, cleaning, and packaging the resume."""

import argparse
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
BUILD_DIR = ROOT / "build"
OVERLEAF_FILES = (
    "LICENSE",
    "resume-zh_CN.tex",
    "resume.cls",
    "stys/fonts.tex",
    "texs/header_with_photo.tex",
    "texs/sections.tex",
)
IMAGES_README = (
    "如需在简历右上角显示个人证件照，请将照片上传到本目录（images/）并命名为：\n"
    "  photo.jpg、photo.jpeg 或 photo.png\n"
    "\n"
    "同名时优先读取 .jpg > .jpeg > .png。\n"
    "不使用证件照时无需做任何操作，直接编译即可自动收起照片栏。\n"
)


def run_xelatex_job(tex_relpath, jobname):
    """Compile a LaTeX entry file into build/<jobname>.pdf using latexmk or xelatex."""
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    latexmk = shutil.which("latexmk")
    xelatex = shutil.which("xelatex")

    if latexmk:
        commands = [[
            latexmk,
            "-g",
            "-xelatex",
            "-interaction=nonstopmode",
            "-halt-on-error",
            "-file-line-error",
            "-outdir=build",
            f"-jobname={jobname}",
            tex_relpath,
        ]]
    elif xelatex:
        cmd = [
            xelatex,
            "-interaction=nonstopmode",
            "-halt-on-error",
            "-file-line-error",
            "-output-directory=build",
            f"-jobname={jobname}",
            tex_relpath,
        ]
        commands = [cmd, cmd]
    else:
        print(
            "错误：未找到 xelatex（或 latexmk）。\n"
            "  - 不安装本地环境：可直接下载 Word 模板，或使用 Overleaf 在线编译。\n"
            "  - 需要本地编译 PDF：请安装 TeX Live（含 XeLaTeX）后重试。",
            file=sys.stderr,
        )
        return 1

    for cmd in commands:
        result = subprocess.run(cmd, cwd=ROOT)
        if result.returncode != 0:
            log_path = BUILD_DIR / f"{jobname}.log"
            print(f"编译失败（退出码 {result.returncode}）。", file=sys.stderr)
            if log_path.is_file():
                print(f"请查看编译日志：{log_path}", file=sys.stderr)
            return result.returncode
    return 0


def cmd_compile(_args):
    """Compile resume-zh_CN.tex to build/resume.pdf."""
    code = run_xelatex_job("resume-zh_CN.tex", "resume")
    if code == 0:
        print(f"PDF 已生成：{BUILD_DIR / 'resume.pdf'}")
    return code


def cmd_clean(_args):
    """Remove build/resume.* and build/preview.* files while preserving build/personal/."""
    if not BUILD_DIR.exists():
        print("build/ 目录不存在，无需清理。")
        return 0

    removed = []
    for path in sorted(BUILD_DIR.iterdir()):
        if path.is_file() and (path.name.startswith("resume.") or path.name.startswith("preview.")):
            path.unlink()
            removed.append(path.name)

    if removed:
        print(f"已清理 {len(removed)} 个编译文件（build/personal/ 已保留）：{', '.join(removed)}")
    else:
        print("没有需要清理的 resume.* / preview.* 编译产物（build/personal/ 已保留）。")
    return 0


def cmd_doctor(_args):
    """Inspect local Python, python-docx, TeX, and Poppler availability."""
    py_ok = sys.version_info >= (3, 10)
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    docx_ok = importlib.util.find_spec("docx") is not None
    xelatex = shutil.which("xelatex")
    latexmk = shutil.which("latexmk")
    pdftoppm = shutil.which("pdftoppm")
    pdftotext = shutil.which("pdftotext")

    checks = [
        ("Python >= 3.10", py_ok, f"{py_ver} ({sys.executable})"),
        ("python-docx", docx_ok, "已安装" if docx_ok else "未安装（运行 python -m pip install -r requirements.txt）"),
        ("xelatex", bool(xelatex), xelatex or "未找到（仅本地编译 LaTeX PDF 时需要）"),
        ("latexmk", bool(latexmk), latexmk or "未找到（可选，缺少时将回退为运行两次 xelatex）"),
        ("pdftoppm", bool(pdftoppm), pdftoppm or "未找到（仅维护预览图 preview 命令需要）"),
        ("pdftotext", bool(pdftotext), pdftotext or "未找到（仅维护者提取 PDF 文本检查时需要）"),
    ]

    print("=== 本地环境体检 ===")
    for label, ok, detail in checks:
        status = "[OK]  " if ok else "[缺失]"
        print(f"{status} {label:14s} : {detail}")

    print("\n=== 场景可用性评估 ===")
    print("[可用] Word / WPS 模板直接编辑：无需安装任何命令行工具")
    print("[可用] Overleaf 在线编译：无需安装任何本地 TeX 环境")
    if py_ok and docx_ok:
        print("[可用] AI 脚本生成 Word（scripts/build_resume.py --format docx）")
    else:
        print("[待补] AI 脚本生成 Word：需 Python 3.10+ 与 python-docx（pip install -r requirements.txt）")
    if xelatex:
        print("[可用] 本地 XeLaTeX 编译 PDF（scripts/cli.py compile / --format pdf）")
    else:
        print("[待补] 本地 XeLaTeX 编译 PDF：未检测到 xelatex，可改用 Overleaf 或安装 TeX Live")
    if xelatex and pdftoppm:
        print("[可用] 维护者刷新预览图（scripts/cli.py preview）")
    else:
        print("[待补] 维护者刷新预览图：需同时具备 xelatex 与 pdftoppm")
    return 0


def cmd_overleaf_zip(args):
    """Build a minimal, clean source ZIP for Overleaf."""
    output = args.output.resolve() if args.output.is_absolute() else (ROOT / args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    missing = [rel for rel in OVERLEAF_FILES if not (ROOT / rel).is_file()]
    if missing:
        print(f"错误：缺少打包必需文件：{', '.join(missing)}", file=sys.stderr)
        return 1

    entries = {rel: (ROOT / rel).read_bytes() for rel in OVERLEAF_FILES}
    entries["images/README.txt"] = IMAGES_README.encode("utf-8")

    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for arcname in sorted(entries):
            archive.writestr(arcname, entries[arcname])

    print(f"Overleaf 极简源码包已生成：{output}（共 {len(entries)} 个文件）")
    return 0


def cmd_preview(args):
    """Refresh examples/resume.pdf, images/preview.png, and optionally examples/resume.docx."""
    code = run_xelatex_job("examples/preview.tex", "preview")
    if code != 0:
        return code

    preview_pdf = BUILD_DIR / "preview.pdf"
    target_pdf = ROOT / "examples/resume.pdf"
    shutil.copyfile(preview_pdf, target_pdf)
    print(f"已更新示例 PDF：{target_pdf}")

    pdftoppm = shutil.which("pdftoppm")
    if not pdftoppm:
        print("错误：未找到 pdftoppm（Poppler），无法生成 images/preview.png。", file=sys.stderr)
        return 1

    result = subprocess.run(
        [pdftoppm, "-singlefile", "-r", "144", "-png", "build/preview.pdf", "images/preview"],
        cwd=ROOT,
    )
    if result.returncode != 0:
        print(f"错误：pdftoppm 执行失败（退出码 {result.returncode}）。", file=sys.stderr)
        return result.returncode
    print(f"已更新预览图：{ROOT / 'images/preview.png'}")

    if args.with_docx:
        with TemporaryDirectory(prefix="resume-preview-docx-") as tmp:
            docx_cmd = [
                sys.executable,
                str(ROOT / "scripts/build_resume.py"),
                str(ROOT / "examples/resume-data.json"),
                "--format",
                "docx",
                "--out-dir",
                tmp,
            ]
            docx_res = subprocess.run(docx_cmd, cwd=ROOT)
            if docx_res.returncode != 0:
                return docx_res.returncode
            target_docx = ROOT / "examples/resume.docx"
            shutil.copyfile(Path(tmp) / "resume.docx", target_docx)
            print(f"已更新示例 Word：{target_docx}")

    return 0


def build_parser():
    """Construct the top-level CLI argument parser."""
    parser = argparse.ArgumentParser(description="广东工业大学集成电路学院简历模板跨平台辅助工具。")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_compile = subparsers.add_parser("compile", help="使用 XeLaTeX 编译 resume-zh_CN.tex 到 build/resume.pdf")
    p_compile.set_defaults(func=cmd_compile)

    p_clean = subparsers.add_parser("clean", help="清理 build/resume.* 与 build/preview.*（保留 build/personal/）")
    p_clean.set_defaults(func=cmd_clean)

    p_doctor = subparsers.add_parser("doctor", help="检查本地 Python、python-docx、XeLaTeX 与 Poppler 环境")
    p_doctor.set_defaults(func=cmd_doctor)

    p_zip = subparsers.add_parser("overleaf-zip", help="生成仅含核心编译文件的 Overleaf 极简源码包")
    p_zip.add_argument(
        "--output",
        type=Path,
        default=Path("build/resume-overleaf.zip"),
        help="输出 ZIP 路径（默认 build/resume-overleaf.zip）",
    )
    p_zip.set_defaults(func=cmd_overleaf_zip)

    p_preview = subparsers.add_parser("preview", help="刷新 examples/resume.pdf 与 images/preview.png")
    p_preview.add_argument(
        "--with-docx",
        action="store_true",
        help="同步根据 examples/resume-data.json 重新生成 examples/resume.docx",
    )
    p_preview.set_defaults(func=cmd_preview)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
