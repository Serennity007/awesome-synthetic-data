#!/usr/bin/env python3
"""Validate the catalog and render the English and Chinese README files."""
from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "catalog.json"
OUTPUTS = {"en": ROOT / "README.md", "zh": ROOT / "README.zh-CN.md"}
ALLOWED_TYPES = {"repository", "benchmark", "paper", "dataset", "framework", "observability", "application"}
SERIES = [
    {"name_en": "Agent Memory", "name_zh": "Agent 记忆", "url": "https://github.com/Serennity007/awesome-agent-memory",
     "focus_en": "Memory layers, temporal graphs, benchmarks and papers", "focus_zh": "记忆层、时序图谱、基准与论文"},
    {"name_en": "Agent Evals", "name_zh": "Agent 评测", "url": "https://github.com/Serennity007/awesome-agent-evals",
     "focus_en": "Agent benchmarks, evaluation frameworks and observability", "focus_zh": "Agent 基准、评测框架与可观测性工具"},
    {"name_en": "Local AI", "name_zh": "本地 AI", "url": "https://github.com/Serennity007/awesome-local-ai",
     "focus_en": "Inference runtimes, desktop apps, on-device deployment and local tuning", "focus_zh": "推理运行时、桌面应用、端侧部署与本地微调"},
    {"name_en": "LLM Reasoning", "name_zh": "LLM 推理", "url": "https://github.com/Serennity007/awesome-llm-reasoning",
     "focus_en": "Open reasoning models, RLVR, inference-time compute and benchmarks", "focus_zh": "开源推理模型、RLVR 后训练、推理时计算与基准"},
    {"name_en": "AI Scientists", "name_zh": "AI 科学家", "url": "https://github.com/Serennity007/awesome-ai-scientists",
     "focus_en": "Autonomous research systems, deep research and scientific agents", "focus_zh": "自主科研系统、深度研究与科研 Agent"},
    {"name_en": "Synthetic Data", "name_zh": "合成数据", "url": "https://github.com/Serennity007/awesome-synthetic-data",
     "focus_en": "Generation, curation, open datasets and tabular/health simulation", "focus_zh": "数据生成、治理、开放数据集与表格/医疗模拟"},
    {"name_en": "Agent Protocols", "name_zh": "Agent 协议", "url": "https://github.com/Serennity007/awesome-agent-protocols",
     "focus_en": "MCP, A2A, ACP, AG-UI, AP2 specifications, SDKs and frameworks", "focus_zh": "MCP、A2A、ACP、AG-UI、AP2 规范、SDK 与框架"},
    {"name_en": "Time Series Foundation Models", "name_zh": "时间序列基础模型", "url": "https://github.com/Serennity007/awesome-time-series-foundation-models",
     "focus_en": "Pretrained forecasters, probabilistic baselines, libraries and benchmarks", "focus_zh": "预训练预测模型、概率基线、工具库与基准"},
    {"name_en": "Agent Skills", "name_zh": "Agent Skills", "url": "https://github.com/Serennity007/awesome-agent-skill-packs",
     "focus_en": "SKILL.md packs for engineering, design, research, security and knowledge work", "focus_zh": "工程、设计、科研、安全与知识工作的 SKILL.md 技能包"},
    {"name_en": "Agent Harnesses", "name_zh": "Agent Harness", "url": "https://github.com/Serennity007/awesome-agent-harnesses",
     "focus_en": "Coding-agent runtimes, fleets, remote control, guardrails and DeepSeek Harness ecosystem", "focus_zh": "编码 Agent 运行时、集群、远程控制、护栏与 DeepSeek Harness 生态"},
    {"name_en": "Context Engineering", "name_zh": "上下文工程", "url": "https://github.com/Serennity007/awesome-context-engineering",
     "focus_en": "Token compression, persistent context, codebase graphs, retrieval and spec-driven workflows", "focus_zh": "token 压缩、持久上下文、代码库图谱、检索与规格驱动工作流"},
    {"name_en": "Generative UI", "name_zh": "生成式 UI", "url": "https://github.com/Serennity007/awesome-generative-ui",
     "focus_en": "Agent frontends, generative UI protocols, design-engineering components and AI design workspaces", "focus_zh": "Agent 前端、生成式 UI 协议、设计工程组件与 AI 设计工作台"},
    {"name_en": "AI Creative Production", "name_zh": "AI 创作生产", "url": "https://github.com/Serennity007/awesome-ai-creative-production",
     "focus_en": "Agentic video pipelines, code-driven film craft, generative video/audio models and creative runtimes", "focus_zh": "Agent 视频流水线、代码驱动影视工艺、生成式视频/音频模型与创作运行时"},
]


def load_catalog() -> dict:
    return json.loads(DATA.read_text(encoding="utf-8"))


def stars(value: int | None) -> str:
    if value is None:
        return "—"
    if value >= 1000:
        return f"{value / 1000:.1f}k"
    return str(value)


def slug(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"\s+", "-", text)


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    for field in ("repo", "title", "tagline_en", "tagline_zh", "updated", "intro_en", "intro_zh"):
        if not data.get(field):
            errors.append(f"missing top-level field: {field}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(data.get("updated", ""))):
        errors.append("updated must use YYYY-MM-DD")
    sections = data.get("sections", [])
    if len(sections) < 3:
        errors.append("a curated catalog needs at least three sections")
    seen_ids: set[str] = set()
    seen_names: set[str] = set()
    seen_urls: set[str] = set()
    for section in sections:
        sid = section.get("id", "")
        if not sid or sid in seen_ids:
            errors.append(f"missing or duplicate section id: {sid!r}")
        seen_ids.add(sid)
        for field in ("title_en", "title_zh", "intro_en", "intro_zh"):
            if not section.get(field):
                errors.append(f"section {sid}: missing {field}")
        if not section.get("items"):
            errors.append(f"section {sid}: empty")
            continue
        for item in section["items"]:
            name = item.get("name", "")
            if not name or name in seen_names:
                errors.append(f"missing or duplicate item name: {name!r}")
            seen_names.add(name)
            url = item.get("url", "")
            if not url.startswith("https://"):
                errors.append(f"{name}: URL must start with https://")
            if url in seen_urls:
                errors.append(f"duplicate URL: {url}")
            seen_urls.add(url)
            if item.get("type") not in ALLOWED_TYPES:
                errors.append(f"{name}: invalid type {item.get('type')!r}")
            for field in ("desc_en", "desc_zh"):
                if not item.get(field):
                    errors.append(f"{name}: missing {field}")
            if "stars" in item and not (item["stars"] is None or isinstance(item["stars"], int)):
                errors.append(f"{name}: stars must be an integer or null")
    for pick in data.get("picks", []):
        if pick.get("pick") not in seen_names:
            errors.append(f"pick references unknown item: {pick.get('pick')!r}")
        for field in ("need_en", "need_zh"):
            if not pick.get(field):
                errors.append(f"pick {pick.get('pick')!r}: missing {field}")
    return errors


def render(data: dict, lang: str) -> str:
    zh = lang == "zh"
    title = data["title"]
    tagline = data["tagline_zh" if zh else "tagline_en"]
    intros = data["intro_zh" if zh else "intro_en"]
    principles = data["principles_zh" if zh else "principles_en"]
    contributing = data["contributing_zh" if zh else "contributing_en"]
    switch = "[English](README.md) | [简体中文](README.zh-CN.md)"
    badge_repo = data["repo"]
    lines = [
        f"# {title}",
        "",
        switch,
        "",
        "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) "
        f"![License: MIT](https://img.shields.io/badge/license-MIT-green.svg) "
        f"![Validate](https://github.com/Serennity007/{badge_repo}/actions/workflows/validate.yml/badge.svg)",
        "",
        f"> {tagline}",
        "",
    ]
    for paragraph in intros:
        lines.extend([paragraph, ""])
    sections = data["sections"]
    all_items = [item for section in sections for item in section["items"]]
    github_count = sum(1 for item in all_items if item["url"].startswith("https://github.com/"))
    snapshot = data["updated"]
    if zh:
        lines.append(f"**快照日期 {snapshot}** · **{len(all_items)} 个条目** · **{len(sections)} 个分节** · **{github_count} 个 GitHub 仓库**")
    else:
        lines.append(f"**Snapshot {snapshot}** · **{len(all_items)} entries** · **{len(sections)} sections** · **{github_count} GitHub repositories**")
    lines.append("")

    picks = data.get("picks", [])
    if picks:
        lines.extend(["## 按约束选型" if zh else "## Pick by constraint", ""])
        lines.extend(["| 你需要什么 | 从这里开始 |" if zh else "| What you need | Start with |", "| --- | --- |"])
        names = {item["name"]: item for item in all_items}
        for pick in picks:
            item = names[pick["pick"]]
            need = pick["need_zh" if zh else "need_en"]
            lines.append(f"| {need} | [{item['name']}]({item['url']}) |")
        lines.append("")

    lines.extend(["## AI Builder 系列" if zh else "## The AI Builder series", ""])
    if zh:
        lines.append("本清单是 AI Builder 十三个合集之一，从本地运行、协议、技能、Harness 与生成式界面，到创作生产、推理、记忆、上下文、评测、合成数据、时间序列与自主科研，覆盖构建 AI 系统的主要层：")
    else:
        lines.append("This list is one of thirteen AI Builder collections, covering the layers of building AI systems from local runtimes, skills, harnesses and generative interfaces to creative production, memory, evaluation, time series and autonomous research:")
    lines.append("")
    lines.extend(["| 合集 | 关注点 |" if zh else "| Collection | Focus |", "| --- | --- |"])
    for entry in SERIES:
        lines.append(f"| [{entry['name_zh' if zh else 'name_en']}]({entry['url']}) | {entry['focus_zh' if zh else 'focus_en']} |")
    lines.append("")

    lines.extend(["## 目录" if zh else "## Contents", ""])
    for section in sections:
        heading = section["title_zh" if zh else "title_en"]
        lines.append(f"- [{heading}](#{slug(heading)})")
    lines.append(f"- [{'收录原则' if zh else 'Curation notes'}](#{'收录原则' if zh else 'curation-notes'})")
    lines.append("")

    for section in sections:
        heading = section["title_zh" if zh else "title_en"]
        intro = section["intro_zh" if zh else "intro_en"]
        lines.extend([f"## {heading}", "", intro, ""])
        if zh:
            lines.extend(["| 项目 | 它解决什么 | Stars |", "| --- | --- | ---: |"])
        else:
            lines.extend(["| Project | What it gives you | Stars |", "| --- | --- | ---: |"])
        for item in section["items"]:
            desc = item["desc_zh" if zh else "desc_en"].replace("|", "\\|")
            lines.append(f"| [{item['name']}]({item['url']}) | {desc} | {stars(item.get('stars'))} |")
        lines.append("")

    lines.extend(["## 收录原则" if zh else "## Curation notes", ""])
    lines.extend(f"- {point}" for point in principles)
    lines.extend(["", "## 参与贡献" if zh else "## Contributing", "", contributing, ""])
    if zh:
        lines.append("提交前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)，并运行 `python scripts/build.py --check` 与 `python -m unittest discover -s tests -v`。")
    else:
        lines.append("Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a PR, then run `python scripts/build.py --check` and `python -m unittest discover -s tests -v`.")
    lines.extend(["", "## License", "", "MIT — see [LICENSE](LICENSE).", ""])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if validation fails or READMEs are stale")
    args = parser.parse_args()
    data = load_catalog()
    errors = validate(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    rendered = {lang: render(copy.deepcopy(data), lang) for lang in OUTPUTS}
    if args.check:
        stale = False
        for lang, path in OUTPUTS.items():
            current = path.read_text(encoding="utf-8") if path.exists() else ""
            if current != rendered[lang]:
                print(f"{path.name} is out of date; run python scripts/build.py", file=sys.stderr)
                stale = True
        if stale:
            return 1
        total = sum(len(section["items"]) for section in data["sections"])
        print(f"OK: {data['repo']} has {total} entries in {len(data['sections'])} sections; READMEs are current")
        return 0
    for lang, path in OUTPUTS.items():
        path.write_text(rendered[lang], encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)} ({len(rendered[lang]):,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
