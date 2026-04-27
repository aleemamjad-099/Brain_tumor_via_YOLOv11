🧠 NeuroScan Pro: AI-Driven Brain MRI Segmentation
NeuroScan Pro is a cutting-edge medical diagnostic application designed to assist radiologists and neurosurgeons in detecting and segmenting brain tumors from MRI scans. Utilizing a custom-trained YOLOv11 instance segmentation model, it provides high-precision visual analysis and clinical-grade reporting within a modern, intuitive dashboard.

🚀 Key Features
Precise Instance Segmentation: Leverages YOLOv11 to trace the exact boundaries of detected abnormal masses with high accuracy.

Clinical-Grade Dashboard: A professional, light-themed interface designed for medical environments, focusing on clarity and ease of use.

Real-time Analytics: Displays live inference statistics, including model confidence levels and processing latency.

Automated Clinical Reports: Generates and exports comprehensive PDF diagnostic reports containing segmented images and findings.

Batch Data Export: Feature to package patient scans and AI results into a single ZIP file for seamless clinical sharing.

🛠️ Technology Stack
Artificial Intelligence: YOLOv11 (Ultralytics) for computer vision tasks.

Backend & UI: Python and Streamlit for a fast, responsive web interface.

Image Processing: OpenCV and PIL for handling medical imaging data.

Documentation: FPDF for dynamic PDF generation and Zipfile for data archiving.

📋 Installation and Setup
Clone the Repository:

Bash
git clone https://github.com/YourUsername/NeuroScan-Pro.git
cd NeuroScan-Pro
Install Dependencies:

Bash
pip install -r requirements.txt
Deploy Model Weight:
Ensure your trained best.pt model file is placed in the root directory.

Launch the Application:

Bash
streamlit run app.py
📊 Application Interface
(Insert a high-resolution screenshot of your dashboard here to demonstrate the UI)

🛡️ Disclaimer
This project is developed for academic research and as a proof of concept for AI-assisted diagnostics. It is not intended for independent clinical use without professional medical supervision.

Developed by Aleem Amjad
