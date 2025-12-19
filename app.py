import streamlit as st

from pdf_loader import load_pdf
from pdf_classifier import classify_pdf
from exporter import dataframe_to_excel_bytes

from extractors.tipo1 import extract_tipo1
from extractors.tipo2 import extract_tipo2

st.set_page_config(page_title="PDF → XLS", layout="centered")

st.title("📄 Conversor de PDF para Excel")

files = st.file_uploader("Importe os PDFs", type="pdf", accept_multiple_files=True)

if files:
    for file in files:
        st.divider()
        st.subheader(f"📄 {file.name}")

        pdf = load_pdf(file)
        pdf_type = classify_pdf(pdf)

        if pdf_type == "tipo1":
            df = extract_tipo1(pdf)
        elif pdf_type == "tipo2":
            df = extract_tipo2(pdf)
        else:
            st.error("❌ Tipo de PDF não reconhecido")
            continue

        st.caption(f"📌 Tipo detectado: {pdf_type}")

        if df.empty:
            st.warning("⚠️ Nenhum dado encontrado")
            continue

        # 👀 Prévia
        st.write("🔍 Prévia dos dados:")
        st.dataframe(df.head(20), width="stretch")

        # ⬇️ Download
        excel_bytes = dataframe_to_excel_bytes(df)

        st.download_button(
            label="⬇️ Baixar Excel",
            data=excel_bytes,
            file_name=file.name.replace(".pdf", ".xlsx"),
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
