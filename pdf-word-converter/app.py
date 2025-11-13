import streamlit as st
from pdf2docx import Converter
from docx import Document
from reportlab.pdfgen import canvas
import tempfile



st.set_page_config(page_title = "File Converted" , page_icon = "🔃",  layout = "wide" )
st.title("Simple pdf to Word / Word to pdf converter")
st.write("Create by Himanshu Mishra")
tab1, tab2 = st.tabs(["PDF --> Word", "Word --> PDF"])

with tab1:
    st.header("Conver PDF ️➡️ Word ")
    pdf_file = st.file_uploader("Upload your PDF file which you want to convert", type = ["pdf"],key="pdf_to_word")
    if pdf_file:
        if st.button("Convert to WORD"):
            with st.spinner("Converting YOur PDF to WORD ........"):
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_pdf:
                    temp_pdf.write(pdf_file.read())
                    pdf_path=temp_pdf.name

                    docx_path=pdf_path.replace(".pdf", ".docx")

                    cv = Converter(pdf_path)
                    cv.convert(docx_path)

                    cv.close()

                    with open(docx_path, "rb") as f:
                        st.success("Convertion !!!!")
                        st.download_button("Download your Word File" , f, file_name="Alpha_converted.docx")
                        

with tab2:
    st.header("Conver WORD ️➡️ PDF ")
    word_file = st.file_uploader("Upload your PDF file which you want to convert", type = ["docx"],key="word_to_pdf")
    if word_file:
        if st.button("Convert to PDF"):
            with st.spinner("Converting YOur WORD to PDF ........"):
                with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as temp_word:
                    temp_word.write(word_file.read())
                    word_path=temp_word.name

                    pdf_path=word_path.replace(".docx", ".pdf")
                    doc= Document(word_path)
                    c = canvas.Canvas(pdf_path)
                    y =800
                    for p in doc.paragraphs:
                        text = p.text
                        if text.strip():
                            c.drawString(50, y, text)
                            y -= 20
                            if y < 50:
                                c.showPage()
                                y=800 

                    c.save()

                    with open(pdf_path, "rb") as f:
                        st.success("Convertion completed !!!!")
                        st.download_button("Download your PDF File" , f, file_name="Alpha_converted.docx")



st.markdown("-----------------")
st.caption("Made with ❤️ using streamlit with Himanshu Mishra")