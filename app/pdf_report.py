
from pathlib import Path
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)


def generate_pdf_report(
    question,
    research_results,
    quality_score,
    executive_summary
):

    project_folder = Path(__file__).resolve().parent.parent
    report_folder = project_folder / "reports"

    report_folder.mkdir(parents=True, exist_ok=True)

    filename = (
        "research_report_"
        + datetime.now().strftime("%Y%m%d_%H%M%S")
        + ".pdf"
    )

    pdf_path = report_folder / filename

    document = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    heading_style = styles["Heading2"]

    normal_style = ParagraphStyle(
        "CustomBody",
        parent=styles["BodyText"],
        leading=15,
        spaceAfter=8
    )

    story = []

    # Main title
    story.append(Paragraph(
        "ENTERPRISE INTELLIGENCE AI",
        title_style
    ))

    story.append(Paragraph(
        "AUTONOMOUS RESEARCH REPORT",
        heading_style
    ))

    story.append(Spacer(1, 0.2 * inch))

    # Research details
    story.append(Paragraph(
        "<b>Research Question:</b> "
        + escape(str(question)),
        normal_style
    ))

    story.append(Paragraph(
        "<b>Generated At:</b> "
        + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        normal_style
    ))

    # Executive Summary
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph(
        "1. EXECUTIVE SUMMARY",
        heading_style
    ))

    for line in executive_summary.splitlines():

        if line.strip():
            story.append(Paragraph(
                escape(line),
                normal_style
            ))

    # Web findings
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph(
        "2. WEB RESEARCH FINDINGS",
        heading_style
    ))

    web_data = research_results.get("web", {})

    if web_data.get("error"):

        story.append(Paragraph(
            "Web search failed: "
            + escape(str(web_data["error"])),
            normal_style
        ))

    else:

        web_items = web_data.get("results", [])

        if not web_items:
            story.append(Paragraph(
                "No web results available.",
                normal_style
            ))

        for index, item in enumerate(web_items, 1):

            story.append(Paragraph(
                f"<b>Finding {index}</b>",
                normal_style
            ))

            story.append(Paragraph(
                "<b>Title:</b> "
                + escape(str(item.get("title", "Unknown"))),
                normal_style
            ))

            story.append(Paragraph(
                "<b>URL:</b> "
                + escape(str(item.get("url", "Unavailable"))),
                normal_style
            ))

            story.append(Paragraph(
                "<b>Information:</b> "
                + escape(str(item.get("content", "No content"))),
                normal_style
            ))

    # PDF knowledge findings
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph(
        "3. PDF KNOWLEDGE FINDINGS",
        heading_style
    ))

    knowledge_data = research_results.get("knowledge", {})

    if knowledge_data.get("error"):

        story.append(Paragraph(
            "PDF search failed: "
            + escape(str(knowledge_data["error"])),
            normal_style
        ))

    else:

        pdf_items = knowledge_data.get("results", [])

        if not pdf_items:
            story.append(Paragraph(
                "No PDF results available.",
                normal_style
            ))

        for index, item in enumerate(pdf_items, 1):

            story.append(Paragraph(
                f"<b>Finding {index}</b>",
                normal_style
            ))

            story.append(Paragraph(
                "<b>Source:</b> "
                + escape(str(item.get("source", "Unknown"))),
                normal_style
            ))

            story.append(Paragraph(
                "<b>Page:</b> "
                + escape(str(item.get("page", "Unknown"))),
                normal_style
            ))

            story.append(Paragraph(
                "<b>Content:</b> "
                + escape(str(item.get("content", "No content"))),
                normal_style
            ))

    # Research evaluation
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph(
        "4. RESEARCH EVALUATION",
        heading_style
    ))

    story.append(Paragraph(
        f"<b>Tool Coverage Score:</b> {quality_score:.1f}%",
        normal_style
    ))

    story.append(Paragraph(
        "Note: Tool coverage measures whether selected tools "
        "returned results. It does not verify factual accuracy.",
        normal_style
    ))

    # End
    story.append(Spacer(1, 0.3 * inch))

    story.append(Paragraph(
        "END OF REPORT",
        heading_style
    ))

    # Build PDF
    document.build(story)

    print("\nPDF REPORT GENERATED SUCCESSFULLY!")
    print("PDF Location:", pdf_path)

    return str(pdf_path)
