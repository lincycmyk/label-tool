import streamlit as st
import fitz  # PyMuPDF
import io
import time
import requests
from streamlit_lottie import st_lottie

# --- PAGE CONFIG ---
st.set_page_config(page_title="JKL Farm - Label Protector", page_icon="🚜", layout="centered")

# Helper function for the horse animation
def load_lottieurl(url: str):
    try:
        r = requests.get(url)
        if r.status_code != 200: return None
        return r.json()
    except: return None

# Professional Galloping Horse Animation
lottie_horse = load_lottieurl("https://lottie.host/80249767-f703-4f51-b472-74d75416301f/9U5V3HqK4t.json")

# --- MAIN INTERFACE ---
st.markdown("<h1 style='text-align: center;'>🚜 JKL Farm Label Protector</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: grey;'>Secure Branding for Daily Meesho Labels</p>", unsafe_allow_html=True)

# Main uploader
uploaded_file = st.file_uploader("Upload your daily Meesho PDF", type="pdf", label_visibility="collapsed")

if uploaded_file is not None:
    # The Horse Animation
    if lottie_horse:
        st_lottie(lottie_horse, speed=1.2, height=200, key="horse")
    
    with st.status("🐎 JKL Farm Horse is processing your shipment...", expanded=True) as status:
        try:
            original_name = uploaded_file.name
            doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
            
            # Sleek footer coordinates (710 to 770)
            # This fits perfectly at the bottom of 8.5x11 pages
            rect = fitz.Rect(0, 710, 612, 770) 

            for page in doc:
                # 1. DRAW BLACK BOX
                page.draw_rect(rect, color=(0, 0, 0), fill=(0, 0, 0))
                # 2. INSERT CENTERED TEXT
                # 'hebo' is bold, 'helv' is regular
                text = f'<span>Packed under <b>CCTV</b> Surveillance</span>'
                page.insert_htmlbox(
                    rect, 
                    text, 
                    css="* {font-family: sans-serif; text-align: center; color: #fff; font-size: 30px; margin-top: 10px;}"
                )

            output_pdf = io.BytesIO()
            doc.save(output_pdf)
            doc.close()
            
            time.sleep(1) # Short pause for the horse
            status.update(label="✅ Labels Branded!", state="complete", expanded=False)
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
st.caption("Admin Tool v4.0 | Optimized for Meesho Shipping Labels")