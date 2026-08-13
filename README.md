# VitalBridge – Smart Universal Anaesthesia Data Digitizer

> **From Monitor Data to Intelligent Visualization**

VitalBridge is a professional healthcare dashboard prototype designed to ingest, normalize, and visualize anaesthesia monitor data. It bridges raw analog outputs (screenshots/images), digital logs (CSV/Excel), and manual inputs into a unified clinical visualization and decision-support pipeline.

---

## 🏥 Prototype Features

### 1. Ingestion Pipeline
*   **File Upload (CSV/Excel)**: Automatically maps non-standard column headers (e.g. `Pulse` -> `HR`, `SYS` -> `SBP`) and computes missing variables like Mean Arterial Pressure (MAP).
*   **Image OCR (OpenCV + Tesseract)**: Preprocesses screen captures of vital monitors (resizing, denoising, CLAHE contrast enhancement, adaptive thresholding, sharpening) and extracts values for manual verification.
*   **Manual Entry**: Provides a quick-log cockpit interface for ad-hoc clinical testing.
*   **LAN Monitor Abstraction**: A future-ready adapter module prepared for Modbus, HL7, and Serial streams.

### 2. Machine Learning Decision-Support
*   Runs a local **Random Forest Classifier** to analyze six core parameters: Heart Rate (HR), Oxygen Saturation ($SpO_2$), Systolic BP (SBP), Diastolic BP (DBP), End-Tidal Carbon Dioxide ($EtCO_2$), and Respiratory Rate (RR).
*   Classifies states into: `Stable`, `Attention Required`, or `Critical Trend`.
*   Provides a continuous **Risk Score Gauge** and **Prediction Confidence** output.

### 3. Interactive Visualizations
*   **2D Vital Trends**: Responsive line charts for each vital sign parameter with zoom, pan, and tooltips.
*   **3D Vital Space**: Tracks the patient's physiological trajectory over time in a 3D coordinate space ($HR \times SpO_2 \times EtCO_2$).
*   **3D Patient Vital Landscape**: Visualizes patient states clustered by prediction alerts and continuous risk index size.
*   **Physiological Analytics**: Includes a normalized **Vital Profile Radar** and a temporal **Vital Heatmap** to spot creeping systemic drifts.
*   **Correlation Matrix**: Provides a Pearson correlation heatmap to analyze coupled biological systems.

---

## 📁 Project Structure

```text
vitalbridge/
├── app.py                     # Entry point & Reception Center
├── pages/                     # Multipage layouts
│   ├── overview.py            # Clinical cockpit, cards, & manual entry
│   ├── data_import.py         # CSV & Excel bulk data loading
│   ├── image_ocr.py           # Monitor screenshot upload & OCR verification
│   ├── trends.py              # 2D Trend charts
│   ├── visualization_3d.py    # 3D Space & 3D Landscape
│   ├── analytics.py           # Radar, Heatmap, & Correlation Matrix
│   └── reports.py             # Digital summaries & PDF/CSV exporters
├── adapters/                  # Device & file format standardization
│   ├── csv_adapter.py         # Tabular data parser & column mapper
│   ├── image_adapter.py       # OCR pipeline connector
│   ├── manual_adapter.py      # Form data standardizer
│   └── monitor_adapter.py     # Future LAN device receiver hook
├── ocr/                       # Computer Vision modules
│   ├── preprocess.py          # OpenCV image processing stages
│   └── extractor.py           # Text recognition & regex parser
├── visualization/             # Plotly configuration templates
│   ├── trends.py
│   ├── radar.py
│   ├── heatmap.py
│   ├── visualization_3d.py
│   ├── correlation.py
│   └── risk_gauge.py
├── utils/                     # Core logic
│   ├── validation.py          # Clinical parameter boundary checking
│   ├── normalization.py       # Min-Max scaler mapping
│   ├── prediction.py          # Random Forest inference & Demo generator
│   └── pdf_generator.py       # ReportLab PDF compiler
├── model/                     # Saved binary weights
│   ├── train_model.py         # Synthetic training pipeline script
│   └── vital_model.pkl        # Serialized Random Forest bundle
├── data/
│   └── demo_vitals.csv        # Generated training dataset
└── requirements.txt           # Environment dependencies
```

---

## 🚀 Running the App

1.  **Clone the workspace** and install all Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: To utilize the live OCR, install the [Tesseract binary](https://github.com/UB-Mannheim/tesseract/wiki) and append it to your system PATH. If absent, the application gracefully activates demo extraction mode.)*

2.  **Generate the training dataset and train the model weights**:
    ```bash
    python train_model.py
    ```

3.  **Launch the Streamlit app**:
    ```bash
    streamlit run app.py
    ```

---

## ⚠️ Disclaimer
**Prototype Trend Classification Only — Not a Medical Diagnosis.**
VitalBridge is a clinical research prototype for data digitization and visualization. It is not clinically validated. The decision-support indications do not represent guaranteed medical diagnoses and must not substitute professional clinical judgment. All processing runs locally on the edge to maintain strict patient privacy.
