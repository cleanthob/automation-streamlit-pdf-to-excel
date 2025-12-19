def classify_pdf(pdf):
    text = "\n".join(
        (pdf.pages[i].extract_text() or "") for i in range(min(2, len(pdf.pages)))
    ).upper()

    if "RELATÓRIO ANALÍTICO DE TITULAR AUTORAL E SUAS OBRAS" in text:
        return "tipo2"

    if "DEMONSTRATIVO DO TITULAR TOTAL" in text:
        return "tipo1"

    return None
