
def generate_executive_summary(question, research_results):

    web_results = research_results.get("web", {}).get("results", [])
    pdf_results = research_results.get("knowledge", {}).get("results", [])

    summary = []

    summary.append("EXECUTIVE SUMMARY")
    summary.append("=" * 50)

    summary.append("\nResearch Objective:")
    summary.append(question)

    summary.append("\nResearch Overview:")

    summary.append(
        f"The research agent collected "
        f"{len(web_results)} web search results and "
        f"{len(pdf_results)} PDF knowledge results."
    )

    summary.append("\nKey Findings:")

    if web_results:

        for index, item in enumerate(web_results, start=1):

            summary.append(
                f"{index}. {item.get('title', 'Unknown source')}"
            )

    else:
        summary.append("No web findings available.")

    if pdf_results:

        summary.append("\nPDF Findings:")

        for index, item in enumerate(pdf_results, start=1):

            summary.append(
                f"{index}. Page {item.get('page', 'Unknown')}: "
                f"{item.get('content', '')[:250]}"
            )

    else:
        summary.append("\nNo PDF findings available.")

    summary.append("\nResearch Limitations:")

    summary.append(
        "The summary is generated from retrieved source information. "
        "The findings require independent fact verification."
    )

    return "\n".join(summary)
