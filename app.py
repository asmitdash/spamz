import io
import streamlit as st
from pypdf import PdfReader, PdfWriter

st.set_page_config(page_title="PDF Merger", page_icon="📎", layout="centered")

st.title("PDF Merger")
st.caption("Upload 2 or more PDFs, drag to reorder, download a single merged file.")

uploaded = st.file_uploader(
    "Drop PDFs here",
    type=["pdf"],
    accept_multiple_files=True,
)

if uploaded:
    st.subheader("Merge order")
    names = [f.name for f in uploaded]
    order = st.multiselect(
        "Reorder (top → bottom = first → last in output)",
        options=names,
        default=names,
    )

    missing = [n for n in names if n not in order]
    if missing:
        st.warning(f"Excluded from output: {', '.join(missing)}")

    output_name = st.text_input("Output filename", value="merged.pdf")
    if not output_name.lower().endswith(".pdf"):
        output_name += ".pdf"

    if st.button("Merge", type="primary", disabled=len(order) < 2):
        writer = PdfWriter()
        by_name = {f.name: f for f in uploaded}
        try:
            for name in order:
                reader = PdfReader(by_name[name])
                for page in reader.pages:
                    writer.add_page(page)
            buf = io.BytesIO()
            writer.write(buf)
            buf.seek(0)
            st.success(f"Merged {len(order)} files → {len(writer.pages)} pages")
            st.download_button(
                "Download merged PDF",
                data=buf,
                file_name=output_name,
                mime="application/pdf",
            )
        except Exception as e:
            st.error(f"Merge failed: {e}")
    elif len(order) < 2:
        st.info("Pick at least 2 files to merge.")
else:
    st.info("Upload at least 2 PDFs to begin.")
