# pages/image_ocr.py

import streamlit as st
from utils.theme import inject_theme_and_header, inject_disclaimer
from ocr.preprocess import preprocess_image
from adapters.image_adapter import parse_image_vitals
from adapters.manual_adapter import parse_manual_vitals
from utils.validation import validate_vitals
from utils.prediction import load_bundle, predict_vitals
from datetime import datetime

st.set_page_config(
    page_title="VitalBridge - Image OCR",
    page_icon="📷",
    layout="wide"
)

inject_theme_and_header()

st.subheader("📷 Monitor Image OCR Data Digitizer")

st.warning("🔬 EXPERIMENTAL / DEMO FUNCTIONALITY: OCR transcription of medical monitor screens is sensitive to ambient lighting, reflections, and camera angles. Always verify values before logging.")

uploaded_img = st.file_uploader("Upload Vital Monitor Screen Capture", type=["png", "jpg", "jpeg"])

if uploaded_img is not None:
    img_bytes = uploaded_img.read()
    
    # Process image with OpenCV
    with st.spinner("🔧 Running CV Preprocessing & OCR Extraction..."):
        try:
            cv_results = preprocess_image(img_bytes)
            # Extract vitals via image adapter
            extracted_vitals, tesseract_ok = parse_image_vitals(cv_results["processed_cv2_image"].tobytes())
            
            st.success("Analysis complete!")
            
            # Show original and preprocessed images side-by-side
            c_img1, c_img2 = st.columns(2)
            with c_img1:
                st.image(cv_results["original"], caption="Original Uploaded Monitor Image", use_container_width=True)
            with c_img2:
                st.image(cv_results["preprocessed"], caption="OpenCV Preprocessed Image (Adaptive Thresh/Sharpened)", use_container_width=True)
                
            if not tesseract_ok:
                st.info("💡 *Note: Tesseract OCR is not installed or configured on the host machine. Displaying high-fidelity simulated values for demonstration.*")
                
            # Verification Table & Editor Form
            st.markdown("### 🔍 Extracted Vitals Verification & Correction")
            st.write("Review the CV confidence levels below. Please adjust any misread digits before logging.")
            
            # Form for editing values
            with st.form("ocr_verification_form"):
                v_cols = st.columns(6)
                
                # Parameters to check
                params_list = ["HR", "SpO2", "SBP", "DBP", "EtCO2", "RR"]
                labels = {
                    "HR": "Heart Rate (bpm)",
                    "SpO2": "SpO₂ (Sat %)",
                    "SBP": "Systolic BP (mmHg)",
                    "DBP": "Diastolic BP (mmHg)",
                    "EtCO2": "EtCO₂ (mmHg)",
                    "RR": "Resp. Rate (/min)"
                }
                
                edited_vals = {}
                
                for idx, param in enumerate(params_list):
                    with v_cols[idx]:
                        ext_val = extracted_vitals[param]["extracted"]
                        conf = extracted_vitals[param]["confidence"]
                        
                        st.markdown(f"**{param}** (Conf: `{conf}%`)")
                        st.caption(f"Raw Extracted: `{ext_val}`")
                        
                        # Input fields for correction
                        edited_vals[param] = st.number_input(
                            labels[param], 
                            min_value=0, 
                            max_value=300, 
                            value=int(ext_val),
                            key=f"ocr_edit_{param}"
                        )
                
                submit_verified = st.form_submit_button("✅ Accept, Predict & Log Reading", type="primary", use_container_width=True)
                
                if submit_verified:
                    # Parse values
                    vitals = parse_manual_vitals(
                        edited_vals["HR"], 
                        edited_vals["SpO2"], 
                        edited_vals["SBP"], 
                        edited_vals["DBP"], 
                        edited_vals["EtCO2"], 
                        edited_vals["RR"]
                    )
                    
                    errors = validate_vitals(vitals)
                    if errors:
                        for err in errors:
                            st.error(err)
                    else:
                        # Predict and log
                        bundle = load_bundle()
                        label, conf, risk = predict_vitals(bundle, vitals)
                        
                        new_row = {
                            "Timestamp": datetime.now().strftime("%H:%M:%S"),
                            **vitals,
                            "Prediction": label,
                            "Confidence": round(conf * 100, 1),
                            "Risk Score": round(risk, 1)
                        }
                        
                        st.session_state.history.append(new_row)
                        st.session_state.case_info["Monitor Source"] = f"OCR Capture ({uploaded_img.name})"
                        st.session_state.case_info["Data Source"] = "Monitor Image OCR"
                        st.session_state.case_info["is_active"] = True
                        
                        st.success("Reading successfully verified and predicted! Go to 'Overview' or 'Live Trends'.")
                        st.rerun()
                        
        except Exception as e:
            st.error(f"Failed to process image: {str(e)}")

inject_disclaimer()
