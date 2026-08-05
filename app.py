import streamlit as st
import fitz  # PyMuPDF
import io
import time

# --- PAGE CONFIG ---
st.set_page_config(page_title="JKL Farm - Label Protector", page_icon="🚜", layout="centered")

# --- MAIN INTERFACE ---
st.markdown("<h1 style='text-align: center;'>🚜 JKL Farm Label Protector</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: grey;'>Secure Branding for Daily Meesho Labels</p>", unsafe_allow_html=True)

# Main uploader
uploaded_file = st.file_uploader("Upload your daily Meesho PDF", type="pdf", label_visibility="collapsed")

if uploaded_file is not None:
    # Native animated status box
    with st.status("🐎 JKL Farm Horse is processing your shipment...", expanded=True) as status:
        try:
            original_name = uploaded_file.name
            doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
            
            # Sleek footer coordinates (710 to 770)
            rect = fitz.Rect(0, 710, 612, 770) 

            for page in doc:
                # 1. DRAW BLACK BOX
                page.draw_rect(rect, color=(0, 0, 0), fill=(0, 0, 0))
                # 2. INSERT CENTERED TEXT
                text = f'<span>Packed under <b>CCTV</b> Surveillance</span>'
                page.insert_htmlbox(
                    rect, 
                    text, 
                    css="* {font-family: sans-serif; text-align: center; color: #fff; font-size: 30px; margin-top: 10px;}"
                )

            output_pdf = io.BytesIO()
            doc.save(output_pdf)
            doc.close()
            
            time.sleep(1) # Visual pause
            status.update(label="✅ Labels Branded Successfully!", state="complete", expanded=False)
            st.balloons() 
            
            st.download_button(
                label=f"📥 Download Protected_{original_name}",
                data=output_pdf.getvalue(),
                file_name=f"Protected_{original_name}", 
                mime="application/pdf",
                use_container_width=True
            )
            
        except Exception as e:
            st.error(f"Error processing PDF: {e}")

st.markdown("---")
st.caption("Admin Tool v4.2 | Optimized for Nagercoil Operations")
