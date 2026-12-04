"""Build a personal resume from UTF-8 JSON using the repository templates."""

import argparse
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory, mkdtemp
from urllib.parse import quote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
CONTACT_FIELDS = ("phone", "email", "city", "github", "website", "website_label")
SECTION_ICONS = {
    "教育背景": "faGraduationCap",
    "实习经历": "faBriefcase",
    "工作经历": "faBriefcase",
    "项目经历": "faUsers",
    "专业技能": "faGears",
    "课程设计": "faFlask",
    "荣誉奖项": "faAward",
    "校园经历": "faPeopleGroup",
    "科研经历": "faMicroscope",
    "技术作品": "faFolderOpen",
    "个人总结": "faUser",
}
TEX_ESCAPES = str.maketrans({
    "\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "%": r"\%",
    "#": r"\#", "&": r"\&", "_": r"\_", "$": r"\$",
    "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
})


@dataclass
class Bullet:
    label: str
    text: str


@dataclass
class TitlePart:
    text: str
    style: str


@dataclass
class Entry:
    title: list[TitlePart]
    date: str
    tools: str
    role: str
    lines: list[str]
    bullets: list[Bullet]

    @property
    def has_details(self):
        return bool(self.tools or self.role or self.lines or self.bullets)


@dataclass
class Section:
    title: str
    entries: list[Entry]

    @property
    def icon(self):
        return SECTION_ICONS.get(self.title, "faFolderOpen")


@dataclass
class Resume:
    name: str
    contact: dict[str, str]
    photo: Path | None
    sections: list[Section]


def check_type(value, expected, location):
    if not isinstance(value, expected):
        raise ValueError(f"{location} 应为 {expected.__name__}。")
    return value


def clean_text(value, location, *, trim=True):
    text = re.sub(r"[ \t\r\n\f\v]+", " ", check_type(value, str, location))
    return text.strip() if trim else text


def read_text(data, key, location):
    return clean_text(data.get(key, ""), f"{location}.{key}")


def read_list(data, key, location):
    return check_type(data.get(key, []), list, f"{location}.{key}")


def read_entry_title(value, location, default_style):
    if isinstance(value, str):
        text = clean_text(value, location)
        return [TitlePart(text, default_style)] if text else []

    parts = []
    for index, part in enumerate(check_type(value, list, location), 1):
        item = f"{location}[{index}]"
        check_type(part, dict, item)
        text = clean_text(part.get("text", ""), f"{item}.text", trim=False)
        style = read_text(part, "style", item) or "normal"
        if style not in {"normal", "bold", "italic"}:
            raise ValueError(f"{item}.style 应为 normal、bold 或 italic。")
        if text:
            parts.append(TitlePart(text, style))
    return parts if any(part.text.strip() for part in parts) else []


def load_entry(data, location):
    check_type(data, dict, location)
    bullets = []
    for index, bullet in enumerate(read_list(data, "bullets", location), 1):
        item = f"{location}.bullets[{index}]"
        check_type(bullet, dict, item)
        label = read_text(bullet, "label", item)
        text = read_text(bullet, "text", item)
        if label or text:
            bullets.append(Bullet(label, text))
    lines = [clean_text(line, f"{location}.lines") for line in read_list(data, "lines", location)]
    lines = [line for line in lines if line]
    tools = read_text(data, "tools", location)
    role = read_text(data, "role", location)
    default_style = "bold" if tools or role or lines or bullets else "normal"
    return Entry(
        title=read_entry_title(data.get("title", ""), f"{location}.title", default_style),
        date=read_text(data, "date", location),
        tools=tools,
        role=role,
        lines=lines,
        bullets=bullets,
    )


def load_resume(source):
    data = check_type(json.loads(source.read_text(encoding="utf-8-sig")), dict, "简历资料")
    name = read_text(data, "name", "简历资料")
    if not name:
        raise ValueError("请填写姓名（name）。")

    raw_contact = check_type(data.get("contact", {}), dict, "contact")
    contact = {key: read_text(raw_contact, key, "contact") for key in CONTACT_FIELDS}
    if contact["website"]:
        website = urlsplit(contact["website"])
        if website.scheme not in {"http", "https"} or not website.hostname or " " in contact["website"]:
            raise ValueError("contact.website 应为完整的 http:// 或 https:// 链接。")
        if not contact["website_label"]:
            contact["website_label"] = contact["website"] if len(contact["website"]) <= 55 else website.hostname

    photo_name = check_type(data.get("photo", ""), str, "photo").strip()
    photo = None
    if photo_name:
        relative = Path(photo_name)
        if relative.anchor:
            raise ValueError("photo 应填写相对于 JSON 文件的路径。")
        photo = (source.parent / relative).resolve()
        if photo.suffix.lower() not in {".jpg", ".jpeg", ".png"} or not photo.is_file():
            raise ValueError("photo 应指向存在的 JPG、JPEG 或 PNG 文件。")
        with photo.open("rb") as image:
            expected = b"\x89PNG\r\n\x1a\n" if photo.suffix.lower() == ".png" else b"\xff\xd8\xff"
            if image.read(len(expected)) != expected:
                raise ValueError("照片内容与 JPG 或 PNG 扩展名不一致。")

    sections = []
    for index, section in enumerate(read_list(data, "sections", "简历资料"), 1):
        location = f"sections[{index}]"
        check_type(section, dict, location)
        title = read_text(section, "title", location)
        entries = [
            load_entry(entry, f"{location}.entries[{position}]")
            for position, entry in enumerate(read_list(section, "entries", location), 1)
        ]
        entries = [entry for entry in entries if entry.title or entry.date or entry.has_details]
        if entries:
            if not title:
                raise ValueError(f"请填写 {location}.title。")
            sections.append(Section(title, entries))
    if not sections:
        raise ValueError("请在 sections 中填写至少一个有内容的板块。")
    return Resume(name, contact, photo, sections)


def tex_text(text):
    return text.translate(TEX_ESCAPES)


def tex_title_part(part):
    text = tex_text(part.text)
    command = {"bold": "textbf", "italic": "textit"}.get(part.style)
    return rf"\{command}{{{text}}}" if command else text


def tex_sections(resume):
    lines = []
    for section in resume.sections:
        lines.append(rf"\sectionTitle{{{tex_text(section.title)}}}{{\{section.icon}}}")
        for entry in section.entries:
            title = "".join(tex_title_part(part) for part in entry.title)
            date = tex_text(entry.date)
            if title or date:
                if entry.has_details:
                    lines.append(rf"\datedsubsection{{{title}}}{{{date}}}")
                else:
                    lines.append(rf"\datedline{{{title}}}{{{date}}}")
            if entry.tools and entry.role:
                lines.append(rf"\role{{{tex_text(entry.tools)}}}{{{tex_text(entry.role)}}}")
            elif entry.tools or entry.role:
                detail = tex_text(entry.tools or entry.role)
                if entry.tools:
                    detail = rf"\textit{{{detail}}}"
                lines.append(rf"\normalline{{\textcolor{{secondary}}{{{detail}}}}}")
            lines.extend(rf"\normalline{{{tex_text(line)}}}" for line in entry.lines)
            if entry.bullets:
                lines.append(r"\begin{itemize}")
                for bullet in entry.bullets:
                    parts = []
                    if bullet.label:
                        parts.append(rf"\textbf{{{tex_text(bullet.label)}}}")
                    if bullet.text:
                        parts.append(tex_text(bullet.text))
                    lines.append(r"  \item " + r"\quad ".join(parts))
                lines.append(r"\end{itemize}")
        lines.append("")
    return "\n".join(lines)


def write_latex_project(resume, directory):
    for filename in ("resume.cls", "stys/fonts.tex", "texs/header_with_photo.tex", "LICENSE"):
        output = directory / filename
        output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / filename, output)

    if resume.photo:
        images = directory / "images"
        images.mkdir()
        shutil.copyfile(resume.photo, images / ("photo" + resume.photo.suffix.lower()))

    main = (ROOT / "resume-zh_CN.tex").read_text(encoding="utf-8")
    # Reuse the main file from its layout settings through to the document body.
    appearance = main[main.index(r"\geometry{"):]
    photo_switch = r"\showphototrue" if resume.photo else r"\showphotofalse"
    appearance = re.sub(r"(?m)^\\showphoto(?:true|false).*$", lambda _: photo_switch, appearance, count=1)
    contact = resume.contact
    website = quote(contact["website"], safe=":/?#[]@!$&'()*+,;=%")
    commands = {
        "resumename": resume.name,
        "resumeaddress": contact["city"],
        "resumephone": contact["phone"],
        "resumeemail": contact["email"],
        "githubuser": contact["github"],
        "resumewebsite": website,
        "resumewebsitetext": contact["website_label"],
        "photopath": "images/photo",
    }
    preamble = [r"% !TeX program = xelatex", r"\documentclass{resume}"]
    preamble.extend(rf"\def\{key}{{{tex_text(value)}}}" for key, value in commands.items())
    (directory / "resume-zh_CN.tex").write_text("\n".join(preamble) + "\n\n" + appearance, encoding="utf-8")
    (directory / "texs/sections.tex").write_text(tex_sections(resume), encoding="utf-8")


def build_pdf(project, output):
    xelatex = shutil.which("xelatex")
    if not xelatex:
        raise RuntimeError("未找到 XeLaTeX。可将生成的源码 ZIP 导入 Overleaf，并选择 XeLaTeX 编译。")
    options = [
        "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error",
        "-file-line-error", "-jobname=resume", "resume-zh_CN.tex",
    ]
    latexmk = shutil.which("latexmk")
    commands = [[latexmk, "-norc", "-xelatex", *options]] if latexmk else [[xelatex, *options]] * 2
    for command in commands:
        result = subprocess.run(command, cwd=project, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if result.returncode:
            log = project / "resume.log"
            if log.is_file():
                shutil.copyfile(log, output / "resume-build.log")
            else:
                (output / "resume-build.log").write_bytes(result.stdout)
            raise RuntimeError(f"XeLaTeX 编译失败（退出码 {result.returncode}）。请查看 {output / 'resume-build.log'}。")
    shutil.copyfile(project / "resume.pdf", output / "resume.pdf")


def build_latex(resume, output, compile_pdf):
    with TemporaryDirectory(prefix="resume-latex-") as temporary:
        project = Path(temporary)
        write_latex_project(resume, project)
        archive = output / "resume-latex.zip"
        with ZipFile(archive, "w", compression=ZIP_DEFLATED) as package:
            for path in sorted(project.rglob("*")):
                if path.is_file():
                    package.write(path, arcname=path.relative_to(project).as_posix())
        print(f"LaTeX 源码：{archive}")
        if compile_pdf:
            build_pdf(project, output)
            print(f"PDF：{output / 'resume.pdf'}")


def output_directory(requested):
    if requested is not None:
        path = requested.resolve()
        path.mkdir(parents=True, exist_ok=True)
        if any(path.iterdir()):
            raise ValueError("--out-dir 应指向一个空目录，以免覆盖已有文件。")
        return path
    parent = ROOT / "build/personal"
    parent.mkdir(parents=True, exist_ok=True)
    return Path(mkdtemp(prefix="resume-", dir=parent))


def main():
    parser = argparse.ArgumentParser(description="用一份 JSON 生成 Word 或 LaTeX 简历。")
    parser.add_argument("data", type=Path, help="UTF-8 JSON 资料文件")
    parser.add_argument("--format", choices=("docx", "pdf", "both", "latex"), default="docx")
    parser.add_argument("--out-dir", type=Path, help="产物目录，默认为 build/personal/ 下的新目录")
    args = parser.parse_args()
    try:
        resume = load_resume(args.data.resolve())
        output = output_directory(args.out_dir)
    except (OSError, ValueError) as error:
        parser.exit(1, f"错误：{error}\n")

    failed = False
    if args.format in {"docx", "both"}:
        try:
            from resume_word import write_docx

            write_docx(resume, output / "resume.docx")
            print(f"Word：{output / 'resume.docx'}")
        except ImportError as error:
            failed = True
            print(f"Word 生成失败，请运行 python -m pip install python-docx。{error}", file=sys.stderr)
        except (OSError, ValueError, RuntimeError) as error:
            failed = True
            print(f"Word 生成失败：{error}", file=sys.stderr)

    if args.format in {"pdf", "both", "latex"}:
        try:
            build_latex(resume, output, compile_pdf=args.format != "latex")
        except (OSError, ValueError, RuntimeError) as error:
            failed = True
            print(f"LaTeX 生成失败：{error}", file=sys.stderr)

    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
