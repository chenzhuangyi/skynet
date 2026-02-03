#!/usr/bin/env python3
import argparse
import os
import shlex
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Pt


def build_logger(log_path):
    log_file = None
    if log_path:
        os.makedirs(os.path.dirname(log_path), exist_ok=True)
        log_file = open(log_path, "w", encoding="utf-8")

    def _log(message):
        print(message)
        if log_file:
            log_file.write(message + "\n")
            log_file.flush()

    return _log, log_file


def set_run_font(run, size, color=None, bold=False):
    run.font.size = Pt(size)
    run.font.bold = bold
    if color:
        run.font.color.rgb = color


def set_text_frame(text_frame, lines, size, color=None, bold=False):
    text_frame.clear()
    for idx, line in enumerate(lines):
        paragraph = text_frame.paragraphs[0] if idx == 0 else text_frame.add_paragraph()
        paragraph.text = line
        paragraph.level = 0
        for run in paragraph.runs:
            set_run_font(run, size=size, color=color, bold=bold)


def add_title_slide(prs, title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_shape = slide.shapes.title
    subtitle_shape = slide.placeholders[1]
    title_shape.text = title
    subtitle_shape.text = subtitle
    for run in title_shape.text_frame.paragraphs[0].runs:
        set_run_font(run, size=44, bold=True, color=RGBColor(18, 26, 36))
    for run in subtitle_shape.text_frame.paragraphs[0].runs:
        set_run_font(run, size=24, color=RGBColor(80, 90, 100))
    return slide


def add_bullets_slide(prs, title, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title_shape = slide.shapes.title
    title_shape.text = title
    for run in title_shape.text_frame.paragraphs[0].runs:
        set_run_font(run, size=34, bold=True, color=RGBColor(18, 26, 36))
    body_shape = slide.shapes.placeholders[1]
    set_text_frame(body_shape.text_frame, bullets, size=24, color=RGBColor(45, 55, 65))
    return slide


def build_deck(prs, log):
    log("[step] add title slide")
    add_title_slide(
        prs,
        "Claude Code 是如何解放生产力的",
        "从想法到可交付：更快、更稳、更可复制",
    )

    slides = [
        (
            "为什么需要生产力跃迁",
            [
                "需求变化快，手工流程慢",
                "上下文切换频繁，认知负担高",
                "重复劳动占用核心时间",
                "质量问题导致返工",
            ],
        ),
        (
            "Claude Code 的核心能力",
            [
                "深度理解代码与上下文",
                "快速生成可运行方案",
                "自动执行命令与工具",
                "持续对话式迭代",
            ],
        ),
        (
            "端到端工作流",
            [
                "需求澄清 → 方案拆解",
                "代码生成 → 测试补齐",
                "静态检查 → 修复迭代",
                "文档/变更记录 → 输出交付",
            ],
        ),
        (
            "高频提效场景",
            [
                "新功能脚手架与模板化",
                "重构与迁移批量改造",
                "Bug 定位与回归验证",
                "测试用例与 Mock 生成",
            ],
        ),
        (
            "协作与质量提升",
            [
                "统一风格与规范提示",
                "自动化代码审查清单",
                "风险点提示与回滚方案",
                "减少沟通成本",
            ],
        ),
        (
            "可量化收益",
            [
                "开发周期缩短 30–60%",
                "缺陷率下降与返工减少",
                "知识沉淀：最佳实践可复用",
                "工程师专注高价值问题",
            ],
        ),
        (
            "落地路径",
            [
                "从小范围试点开始",
                "固化流程为可复用脚本/Skill",
                "度量指标与持续优化",
                "推广到跨团队协作",
            ],
        ),
        (
            "注意事项",
            [
                "敏感数据脱敏与权限控制",
                "输出需人工审校",
                "保证依赖版本一致性",
                "明确责任与审计",
            ],
        ),
        (
            "总结",
            [
                "更快：减少等待与重复",
                "更稳：质量门禁与复用",
                "更强：团队能力持续增长",
                "现在即可开始试点",
            ],
        ),
    ]

    for title, bullets in slides:
        log(f"[step] add slide: {title}")
        add_bullets_slide(prs, title, bullets)


def main():
    parser = argparse.ArgumentParser(description="Generate PPTX deck.")
    parser.add_argument(
        "--output",
        default="outputs/claude-code-productivity.pptx",
        help="Output PPTX path.",
    )
    parser.add_argument("--log", default="", help="Optional log file path.")
    args = parser.parse_args()

    log, log_file = build_logger(args.log)
    python_cmd = os.path.basename(sys.executable) if sys.executable else "python"
    log(f"$ {shlex.join([python_cmd] + sys.argv)}")
    try:
        import pptx

        log(f"[skill] python-pptx {pptx.__version__}")
    except Exception as exc:
        log(f"[skill] python-pptx (version unavailable: {exc})")

    output_path = os.path.abspath(args.output)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    prs = Presentation()
    prs.core_properties.title = "Claude Code 是如何解放生产力的"
    prs.core_properties.subject = "Productivity deck generated by python-pptx"
    prs.core_properties.author = "Cursor Skill Demo"

    build_deck(prs, log)

    prs.save(output_path)
    log(f"[done] saved: {output_path}")

    if log_file:
        log_file.close()


if __name__ == "__main__":
    main()
