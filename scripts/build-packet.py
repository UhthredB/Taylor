#!/usr/bin/env python3
"""Bundle phase-1.md .. phase-4.md into packet.json, combined .md, self-contained .html, and optional .pdf."""
import argparse
import datetime
import html
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Optional

MARKER = '<script id="taylor-packet" type="application/json">null</script>'
PHASE_FILES = ["phase-1.md", "phase-2.md", "phase-3.md", "phase-4.md"]
PHASE_HEADERS = [
    "# Phase 1: Pre-Call Intelligence Brief",
    "# Phase 2: Red Team Due Diligence",
    "# Phase 3: Independent Verification",
    "# Phase 4: Final Investment Packet",
]
PDF_PHASE_TITLES = [
    "Phase 1: Pre-Call Intelligence Brief",
    "Phase 2: Red Team Due Diligence",
    "Phase 3: Independent Verification",
    "Phase 4: Final Investment Packet",
]


def slugify(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return slug or "startup"


def open_in_browser(path: Path) -> None:
    system = platform.system()
    if system == "Darwin":
        subprocess.Popen(["open", str(path)])
    elif system == "Windows":
        os.startfile(str(path))  # type: ignore[attr-defined]
    else:
        subprocess.Popen(["xdg-open", str(path)])


def find_chrome() -> Optional[str]:
    candidates = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
    ]
    for c in candidates:
        if c and Path(c).exists():
            return str(c)
    return None


def inline_md(text: str) -> str:
    """Convert inline Markdown formatting (links, code, bold, italic) safely to HTML."""
    s = text.replace("\\|", "|")
    s = html.escape(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\[([^\]|]+)\s*\|\s*(https?://[^|\s]+)\s*\|\s*([^\]]+)\]", r'<a href="\2">\1</a> (\3)', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    return s


def split_table_row(line: str) -> list:
    inner = line.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|") and not inner.endswith("\\|"):
        inner = inner[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", inner)]


def md_to_html(md_text: str) -> str:
    """Lightweight stdlib Markdown-to-HTML converter supporting headings, tables, lists, hrs, and paragraphs."""
    lines = md_text.splitlines()
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue
        if stripped == "---":
            out.append("<hr>")
            i += 1
            continue

        m_h = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m_h:
            lvl = len(m_h.group(1))
            lvl = 2 if lvl == 1 else lvl
            out.append(f"<h{lvl}>{inline_md(m_h.group(2))}</h{lvl}>")
            i += 1
            continue

        # Markdown table
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|?$", lines[i + 1].strip()):
            headers = split_table_row(stripped)
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = split_table_row(lines[i])
                rows.append(cells)
                i += 1
            ths = "".join(f"<th>{inline_md(h)}</th>" for h in headers)
            trs = "".join(
                "<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in row) + "</tr>"
                for row in rows
            )
            out.append(f"<table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>")
            continue

        # Unordered list
        if re.match(r"^[-*]\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]):
                item_txt = re.sub(r"^\s*[-*]\s+", "", lines[i]).strip()
                items.append(f"<li>{inline_md(item_txt)}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i]):
                item_txt = re.sub(r"^\s*\d+\.\s+", "", lines[i]).strip()
                items.append(f"<li>{inline_md(item_txt)}</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue

        # Paragraph
        para_lines = []
        while i < len(lines):
            s = lines[i].strip()
            if not s or s == "---" or re.match(r"^#{1,4}\s+", s) or re.match(r"^[-*]\s+", s) or re.match(r"^\d+\.\s+", s) or s.startswith("|"):
                break
            para_lines.append(s)
            i += 1
        out.append(f"<p>{inline_md(' '.join(para_lines))}</p>")

    return "\n".join(out)


def build_pdf(packet: dict, pdf_path: Path) -> bool:
    chrome = find_chrome()
    if not chrome:
        print("Warning: Google Chrome/Chromium not found; skipping PDF generation.", file=sys.stderr)
        return False

    cfg = packet["config"]
    today = datetime.date.today().strftime("%B %d, %Y")
    company = html.escape(packet["companyName"])

    meta_rows = [
        ("Date Generated", today),
        ("Vertical", html.escape(cfg.get("vertical") or "TO BE DETERMINED")),
        ("Investment Stage", html.escape(cfg.get("stage") or "Series A")),
        ("Fund Thesis", html.escape(cfg.get("thesis") or "General VC")),
        ("Call Duration", html.escape(cfg.get("callTime") or "1 hour")),
    ]
    if cfg.get("checkSize"):
        meta_rows.append(("Check Size", html.escape(cfg["checkSize"])))
    meta_html = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in meta_rows)

    sections_html = []
    for idx, body in enumerate(packet["phaseOutputs"]):
        if body:
            sections_html.append(
                f'<div class="pdf-section">'
                f'<div class="pdf-phase-header phase-{idx + 1}">{PDF_PHASE_TITLES[idx]}</div>'
                f'<div class="pdf-content">{md_to_html(body)}</div>'
                f"</div>"
            )

    print_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{company} — Investor Intelligence Packet</title>
<style>
  @page {{ size: A4; margin: 16mm 14mm; }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue", Arial, sans-serif;
    color: #1a1a1a;
    background: #ffffff;
    font-size: 11px;
    line-height: 1.55;
    margin: 0;
  }}
  .cover {{ page-break-after: always; padding-top: 12px; }}
  .pdf-stamp {{
    text-align: right; color: #d32f2f; font-size: 10px; font-weight: 700;
    text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 28px;
  }}
  .pdf-company-name {{ font-size: 34px; font-weight: 700; color: #111; margin-bottom: 4px; }}
  .pdf-subtitle {{ font-size: 17px; color: #666; margin-bottom: 20px; }}
  hr {{ border: none; border-top: 1.5px solid #e0e0e0; margin: 16px 0; }}
  .pdf-meta-table {{ width: 100%; border-collapse: collapse; font-size: 12px; margin-bottom: 28px; }}
  .pdf-meta-table td {{ padding: 8px 10px; border-bottom: 1px solid #eee; }}
  .pdf-meta-table td:first-child {{ font-weight: 600; color: #444; width: 180px; }}
  .pdf-toc h3 {{ font-size: 15px; font-weight: 600; margin-bottom: 10px; color: #333; }}
  .pdf-toc ol {{ padding-left: 20px; font-size: 13px; color: #444; }}
  .pdf-toc li {{ margin: 6px 0; }}
  .pdf-footer {{
    margin-top: 48px; font-size: 10px; color: #888; text-align: center;
    border-top: 1px solid #eee; padding-top: 10px;
  }}
  .pdf-section {{ page-break-after: always; }}
  .pdf-section:last-child {{ page-break-after: auto; }}
  .pdf-phase-header {{
    padding: 9px 16px; color: #fff; font-size: 14px; font-weight: 700;
    margin: 0 0 14px 0; border-radius: 4px;
  }}
  .phase-1 {{ background: #5591c7; }}
  .phase-2 {{ background: #d163a7; }}
  .phase-3 {{ background: #6daa45; }}
  .phase-4 {{ background: #d49617; }}
  .pdf-content h2 {{
    font-size: 13.5px; font-weight: 700; margin: 16px 0 6px; color: #1a1a1a;
    border-left: 3px solid #4f98a3; padding-left: 10px; page-break-after: avoid;
  }}
  .pdf-content h3, .pdf-content h4 {{
    font-size: 12px; font-weight: 700; margin: 12px 0 4px; color: #333; page-break-after: avoid;
  }}
  .pdf-content p {{ margin: 5px 0; }}
  .pdf-content ul, .pdf-content ol {{ padding-left: 18px; margin: 5px 0; }}
  .pdf-content li {{ margin: 3px 0; }}
  .pdf-content table {{
    width: 100%; border-collapse: collapse; margin: 10px 0; font-size: 9.5px; table-layout: auto;
  }}
  .pdf-content th {{
    background: #f3f4f6; font-weight: 700; text-align: left;
    padding: 6px 8px; border: 1px solid #d1d5db; white-space: nowrap;
  }}
  .pdf-content td {{
    padding: 6px 8px; border: 1px solid #d1d5db; vertical-align: top; overflow-wrap: break-word;
  }}
  .pdf-content td:last-child {{ white-space: nowrap; }}
  .pdf-content tr:nth-child(even) td {{ background: #fafafa; }}
  .pdf-content code {{
    background: #f0f0f0; padding: 1px 4px; border-radius: 3px;
    font-family: "SF Mono", Menlo, monospace; font-size: 9.5px;
  }}
  .pdf-content a {{ color: #01696f; text-decoration: none; }}
</style>
</head>
<body>
  <div class="cover">
    <div class="pdf-stamp">PRIVATE &amp; CONFIDENTIAL</div>
    <div class="pdf-company-name">{company}</div>
    <div class="pdf-subtitle">Investor Intelligence Packet</div>
    <hr>
    <table class="pdf-meta-table">{meta_html}</table>
    <div class="pdf-toc">
      <h3>Table of Contents</h3>
      <ol>{''.join(f'<li>{t}</li>' for t in PDF_PHASE_TITLES)}</ol>
    </div>
    <div class="pdf-footer">Generated by Taylor · VC Intelligence ({html.escape(packet.get("modelLabel", "Agent Mode"))})</div>
  </div>
  {''.join(sections_html)}
</body>
</html>"""

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_html = Path(tmpdir) / "print.html"
        tmp_html.write_text(print_doc, encoding="utf-8")
        user_data = Path(tmpdir) / "chrome-profile"
        cmd = [
            chrome,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            f"--user-data-dir={user_data}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            tmp_html.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return pdf_path.exists()


def main() -> int:
    parser = argparse.ArgumentParser(description="Build standalone Taylor VC Intelligence packet.")
    parser.add_argument("--startup", required=True, help="Startup name")
    parser.add_argument("--dir", help="Directory containing phase-1.md .. phase-4.md")
    parser.add_argument("--vertical", default="TO BE DETERMINED")
    parser.add_argument("--stage", default="Series A")
    parser.add_argument("--call-time", default="1 hour")
    parser.add_argument("--check-size", default="")
    parser.add_argument("--thesis", default="General VC")
    parser.add_argument("--model", default="Generated via Agent Subscription")
    parser.add_argument("--pdf", action="store_true", help="Also render a searchable A4 PDF packet via headless Chrome")
    parser.add_argument("--open", action="store_true", help="Open the HTML packet in the default browser")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    slug = slugify(args.startup)
    out_dir = Path(args.dir) if args.dir else repo_root / "output" / slug
    if not out_dir.is_absolute():
        out_dir = repo_root / out_dir

    if not out_dir.exists():
        print(f"Error: output directory not found: {out_dir}", file=sys.stderr)
        return 1

    phase_outputs = []
    for fname in PHASE_FILES:
        fpath = out_dir / fname
        phase_outputs.append(fpath.read_text(encoding="utf-8").strip() if fpath.exists() else "")

    if not any(phase_outputs):
        print(f"Error: no phase-1.md .. phase-4.md files found in {out_dir}", file=sys.stderr)
        return 1

    packet = {
        "companyName": args.startup,
        "generatedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "modelLabel": args.model,
        "config": {
            "vertical": args.vertical,
            "stage": args.stage,
            "callTime": args.call_time,
            "checkSize": args.check_size,
            "thesis": args.thesis,
        },
        "phaseOutputs": phase_outputs,
    }

    packet_json_path = out_dir / "packet.json"
    packet_json_path.write_text(json.dumps(packet, indent=2, ensure_ascii=False), encoding="utf-8")

    today = datetime.date.today().strftime("%B %d, %Y")
    md_parts = [
        f"# {args.startup} — Investor Intelligence Packet\n",
        f"_Generated: {today}_\n\n---\n\n",
    ]
    for header, body in zip(PHASE_HEADERS, phase_outputs):
        if body:
            md_parts.append(f"{header}\n\n{body}\n\n---\n\n")
    md_path = out_dir / f"{slug}-vc-intel.md"
    md_path.write_text("".join(md_parts), encoding="utf-8")

    template_path = repo_root / "index.html"
    template_html = template_path.read_text(encoding="utf-8")
    if MARKER not in template_html:
        print(f"Error: marker not found in {template_path}", file=sys.stderr)
        return 1

    safe_json = json.dumps(packet, ensure_ascii=False).replace("</", "<\\/")
    embedded = f'<script id="taylor-packet" type="application/json">{safe_json}</script>'
    report_html = template_html.replace(MARKER, embedded, 1)

    html_path = out_dir / f"{slug}-vc-intel.html"
    html_path.write_text(report_html, encoding="utf-8")

    pdf_path = out_dir / f"{slug}-vc-intel.pdf"
    pdf_ok = build_pdf(packet, pdf_path) if args.pdf else False

    print(f"Built packet:\n  HTML: {html_path}\n  MD:   {md_path}\n  JSON: {packet_json_path}")
    if pdf_ok:
        print(f"  PDF:  {pdf_path}")

    if args.open:
        open_in_browser(html_path)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
