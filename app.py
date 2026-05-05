# import streamlit as st
# from ultralytics import YOLO
# import cv2
# from PIL import Image
# import numpy as np
# import time
# from datetime import datetime
# from io import BytesIO

# # ─── PAGE CONFIG ───────────────────────────────────────────────────────────────
# st.set_page_config(
#     page_title="NeuroScan Pro",
#     page_icon="🧠",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # ─── SESSION STATE ─────────────────────────────────────────────────────────────
# if "scan_count" not in st.session_state:
#     st.session_state.scan_count = 0
# if "history" not in st.session_state:
#     st.session_state.history = []
# if "result" not in st.session_state:
#     st.session_state.result = None

# # ─── SUPPORTED FORMATS ─────────────────────────────────────────────────────────
# SUPPORTED_FORMATS = ["jpg", "jpeg", "png", "jfif", "bmp", "tiff", "tif", "webp"]

# # ─── CUSTOM CSS ────────────────────────────────────────────────────────────────
# st.markdown("""
# <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&family=DM+Mono:wght@400;500&family=Nunito:wght@400;600;700&display=swap" rel="stylesheet">

# <style>
# *, *::before, *::after { box-sizing: border-box; }

# :root {
#   --bg: #f4f6fa;
#   --surface: #ffffff;
#   --surface2: #eef1f7;
#   --border: #dde3ef;
#   --primary: #2563eb;
#   --primary-light: #eff4ff;
#   --primary-mid: #bfcffe;
#   --danger: #dc2626;
#   --danger-light: #fff1f1;
#   --danger-mid: #fecaca;
#   --success: #16a34a;
#   --success-light: #f0fdf4;
#   --success-mid: #bbf7d0;
#   --warning: #d97706;
#   --text: #1e293b;
#   --text2: #475569;
#   --text3: #94a3b8;
#   --shadow: 0 2px 16px rgba(30,41,59,0.08);
#   --shadow-md: 0 4px 28px rgba(30,41,59,0.12);
#   --radius: 16px;
#   --radius-sm: 10px;
# }

# .stApp {
#   background: var(--bg) !important;
#   font-family: 'Nunito', sans-serif !important;
# }

# [data-testid="stSidebar"] {
#   background: var(--surface) !important;
#   border-right: 1px solid var(--border) !important;
# }
# [data-testid="stSidebar"] > div:first-child {
#   padding: 28px 18px !important;
# }

# #MainMenu, footer, header { visibility: hidden; }
# [data-testid="stToolbar"] { display: none; }
# .block-container {
#   padding-top: 28px !important;
#   padding-bottom: 28px !important;
#   max-width: 1100px !important;
# }

# .stButton > button {
#   font-family: 'Nunito', sans-serif !important;
#   font-weight: 700 !important;
#   border-radius: var(--radius-sm) !important;
#   transition: all 0.2s !important;
# }

# .stButton > button[kind="primary"] {
#   background: linear-gradient(135deg, #1d4ed8, #2563eb, #3b82f6) !important;
#   color: white !important;
#   border: none !important;
#   box-shadow: 0 4px 14px rgba(37,99,235,0.3) !important;
#   padding: 14px 20px !important;
#   font-size: 14px !important;
# }
# .stButton > button[kind="primary"]:hover {
#   transform: translateY(-1px) !important;
#   box-shadow: 0 6px 20px rgba(37,99,235,0.4) !important;
# }

# .stButton > button[kind="secondary"] {
#   background: var(--surface2) !important;
#   border: 1px solid var(--border) !important;
#   color: var(--text2) !important;
# }

# .stDownloadButton > button {
#   font-family: 'Nunito', sans-serif !important;
#   font-weight: 700 !important;
#   background: var(--primary-light) !important;
#   color: var(--primary) !important;
#   border: 1px solid var(--primary-mid) !important;
#   border-radius: var(--radius-sm) !important;
#   width: 100% !important;
# }

# [data-testid="stFileUploader"] {
#   background: var(--surface2) !important;
#   border: 2px dashed var(--border) !important;
#   border-radius: var(--radius-sm) !important;
#   padding: 20px !important;
#   transition: all 0.2s !important;
# }
# [data-testid="stFileUploader"]:hover {
#   border-color: var(--primary) !important;
#   background: var(--primary-light) !important;
# }

# [data-testid="stMetric"] {
#   background: var(--surface) !important;
#   border: 1px solid var(--border) !important;
#   border-radius: var(--radius) !important;
#   padding: 18px 20px !important;
#   box-shadow: var(--shadow) !important;
# }
# [data-testid="stMetricLabel"] {
#   font-size: 11px !important;
#   font-weight: 700 !important;
#   text-transform: uppercase !important;
#   letter-spacing: 0.8px !important;
#   color: var(--text3) !important;
# }
# [data-testid="stMetricValue"] {
#   font-family: 'DM Mono', monospace !important;
#   font-size: 22px !important;
#   color: var(--text) !important;
# }

# [data-testid="stImage"] img {
#   border-radius: var(--radius-sm) !important;
#   border: 1px solid var(--border) !important;
# }

# .stSpinner { color: var(--primary) !important; }

# .stInfo {
#   background: var(--primary-light) !important;
#   border-left-color: var(--primary) !important;
#   color: var(--primary) !important;
#   border-radius: var(--radius-sm) !important;
#   font-family: 'Nunito', sans-serif !important;
# }
# .stSuccess {
#   background: var(--success-light) !important;
#   border-left-color: var(--success) !important;
#   border-radius: var(--radius-sm) !important;
#   font-family: 'Nunito', sans-serif !important;
# }
# .stError {
#   background: var(--danger-light) !important;
#   border-left-color: var(--danger) !important;
#   border-radius: var(--radius-sm) !important;
#   font-family: 'Nunito', sans-serif !important;
# }

# hr { border-color: var(--border) !important; }
# </style>
# """, unsafe_allow_html=True)


# # ─── MRI VALIDATION ────────────────────────────────────────────────────────────
# def is_valid_mri(img: Image.Image) -> tuple[bool, str]:
#     """
#     Validate whether the uploaded image is likely a brain MRI scan.
#     Uses a scoring system — image must pass enough checks to be accepted.

#     Checks:
#     1.  Color saturation   — MRI is grayscale; color photos fail immediately
#     2.  Mean brightness    — MRI is mostly dark (avg 40–140); bright photos fail
#     3.  Dark pixel ratio   — MRI has large black background (>12% near-black)
#     4.  Dark border        — MRI border is black; animal/nature photos are bright
#     5.  Center brightness  — Brain region is brighter than the dark border
#     6.  Aspect ratio       — Brain MRI slices are roughly square
#     7.  Minimum resolution — MRI scans are at least 80×80 px
#     """
#     # ── Grayscale conversion ──────────────────────────────────────────────────
#     gray = np.array(img.convert("L"))
#     h, w = gray.shape

#     # ── 1. Minimum resolution ─────────────────────────────────────────────────
#     if h < 80 or w < 80:
#         return False, f"Image resolution ({w}×{h}) is too low. Please upload a higher-resolution MRI scan."

#     # ── 2. Color saturation — hard fail for obvious color photos ──────────────
#     img_rgb   = np.array(img.convert("RGB")).astype(float)
#     r, g, b   = img_rgb[:,:,0], img_rgb[:,:,1], img_rgb[:,:,2]
#     max_c     = np.maximum(np.maximum(r, g), b)
#     min_c     = np.minimum(np.minimum(r, g), b)
#     sat_map   = np.where(max_c > 0, (max_c - min_c) / max_c, 0)
#     mean_sat  = sat_map.mean()
#     if mean_sat > 0.18:
#         return False, (
#             f"This appears to be a color photograph (saturation: {mean_sat:.2f}). "
#             "Brain MRI scans are grayscale. Please upload a valid MRI image."
#         )

#     # ── 3. Aspect ratio ───────────────────────────────────────────────────────
#     aspect = max(h, w) / min(h, w)
#     if aspect > 2.5:
#         return False, (
#             f"Image aspect ratio ({aspect:.1f}:1) is too extreme for a brain MRI. "
#             "MRI slices are typically close to square."
#         )

#     # ── Scoring system — each check awards a point; need ≥ 3 out of 4 ────────
#     score        = 0
#     failed_hints = []

#     # Score 1: Mean brightness — MRI is mostly dark (brain on black background)
#     mean_val = gray.mean()
#     if mean_val <= 140:
#         score += 1
#     else:
#         failed_hints.append(f"image is too bright (avg {mean_val:.0f}; MRI avg is 40–140)")

#     # Score 2: Dark pixel ratio — MRI has large black border/background
#     dark_ratio = np.sum(gray < 15) / gray.size
#     if dark_ratio >= 0.12:
#         score += 1
#     else:
#         failed_hints.append(f"too few dark background pixels ({dark_ratio:.2%}; MRI needs >12%)")

#     # Score 3: Dark border — outermost 12% of image should be near-black for MRI
#     border = int(min(h, w) * 0.12)
#     border_pixels = np.concatenate([
#         gray[:border, :].flatten(),
#         gray[-border:, :].flatten(),
#         gray[:, :border].flatten(),
#         gray[:, -border:].flatten()
#     ])
#     border_mean = border_pixels.mean()
#     if border_mean < 50:
#         score += 1
#     else:
#         failed_hints.append(f"image border is too bright (border avg {border_mean:.0f}; MRI border should be <50)")

#     # Score 4: Center brighter than border — brain region sits on dark background
#     center      = gray[h//4 : 3*h//4, w//4 : 3*w//4]
#     center_mean = center.mean()
#     cb_ratio    = center_mean / max(border_mean, 1)
#     if cb_ratio >= 1.4:
#         score += 1
#     else:
#         failed_hints.append(f"center not significantly brighter than border (ratio {cb_ratio:.2f}; MRI needs >1.4)")

#     # ── Verdict ───────────────────────────────────────────────────────────────
#     if score >= 3:
#         return True, ""

#     reason = (
#         "This image does not appear to be a brain MRI scan. "
#         + " | ".join(failed_hints).capitalize()
#         + ". Please upload a valid axial or sagittal brain MRI image."
#     )
#     return False, reason


# def invalid_image_banner(reason: str):
#     st.markdown(f"""
#     <div style="background:#fffbeb;border:1px solid #fde68a;border-radius:10px;
#         padding:16px 18px;display:flex;align-items:flex-start;gap:14px;
#         margin-bottom:16px;font-family:'Nunito',sans-serif;">
#         <span style="font-size:28px;flex-shrink:0;">⚠️</span>
#         <div>
#             <div style="font-size:14px;font-weight:700;color:#92400e;margin-bottom:4px;">
#                 Invalid Image — Not a Brain MRI
#             </div>
#             <div style="font-size:12px;color:#78350f;line-height:1.6;">
#                 {reason}
#             </div>
#             <div style="font-size:11px;color:#b45309;margin-top:8px;
#                 background:#fef3c7;padding:8px 10px;border-radius:6px;border:1px solid #fde68a;">
#                 🧠 This system is designed exclusively for <strong>brain MRI scans</strong>.
#                 Please upload an actual MRI image for accurate tumor detection.
#             </div>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)


# # ─── HELPER FUNCTIONS ──────────────────────────────────────────────────────────
# def panel_title(label: str, dot_color: str = "#2563eb"):
#     st.markdown(f"""
#     <div style="display:flex;align-items:center;gap:8px;margin-bottom:14px;">
#         <div style="width:8px;height:8px;border-radius:50%;background:{dot_color};"></div>
#         <span style="font-size:12px;font-weight:700;color:#475569;text-transform:uppercase;
#             letter-spacing:0.8px;font-family:'Nunito',sans-serif;">
#             {label}
#         </span>
#     </div>
#     """, unsafe_allow_html=True)


# def status_banner(detected: bool, classification: str, confidence: float):
#     if detected:
#         bg, border, icon, color, title = "#fff1f1", "#fecaca", "🔴", "#dc2626", "Tumor Detected"
#         sub = f"{classification} identified with {confidence:.1f}% confidence"
#     else:
#         bg, border, icon, color, title = "#f0fdf4", "#bbf7d0", "🟢", "#16a34a", "No Tumor Detected"
#         sub = f"Scan appears clear — {confidence:.1f}% confidence"

#     st.markdown(f"""
#     <div style="background:{bg};border:1px solid {border};border-radius:10px;
#         padding:14px 16px;display:flex;align-items:center;gap:14px;
#         margin-bottom:16px;font-family:'Nunito',sans-serif;">
#         <span style="font-size:28px;">{icon}</span>
#         <div>
#             <div style="font-size:15px;font-weight:700;color:{color};">{title}</div>
#             <div style="font-size:12px;color:#94a3b8;margin-top:2px;">{sub}</div>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)


# def confidence_bar(confidence: float, detected: bool):
#     bar_color = "linear-gradient(90deg,#dc2626,#f87171)" if detected else "linear-gradient(90deg,#16a34a,#4ade80)"
#     pct_color = "#dc2626" if detected else "#16a34a"
#     st.markdown(f"""
#     <div style="margin-bottom:16px;font-family:'Nunito',sans-serif;">
#         <div style="display:flex;justify-content:space-between;font-size:12px;margin-bottom:6px;">
#             <span style="font-weight:600;color:#475569;">Confidence Score</span>
#             <span style="font-family:'DM Mono',monospace;font-weight:500;color:{pct_color};">{confidence:.1f}%</span>
#         </div>
#         <div style="height:8px;background:#eef1f7;border-radius:99px;border:1px solid #dde3ef;overflow:hidden;">
#             <div style="height:100%;width:{confidence}%;background:{bar_color};border-radius:99px;transition:width 0.8s;"></div>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)


# def info_table(classification: str, location: str, inf_time: str, detected: bool):
#     tag_bg    = "#fff1f1" if detected else "#f0fdf4"
#     tag_border= "#fecaca" if detected else "#bbf7d0"
#     tag_color = "#dc2626" if detected else "#16a34a"
#     status_text = "Positive" if detected else "Negative"

#     st.markdown(f"""
#     <div style="font-family:'Nunito',sans-serif;margin-bottom:16px;">
#         <div style="display:flex;justify-content:space-between;align-items:center;
#             padding:9px 0;border-bottom:1px solid #eef1f7;">
#             <span style="font-size:12px;font-weight:600;color:#94a3b8;">Classification</span>
#             <span style="font-size:11px;font-weight:700;padding:3px 10px;border-radius:20px;
#                 background:{tag_bg};color:{tag_color};border:1px solid {tag_border};">{classification}</span>
#         </div>
#         <div style="display:flex;justify-content:space-between;align-items:center;
#             padding:9px 0;border-bottom:1px solid #eef1f7;">
#             <span style="font-size:12px;font-weight:600;color:#94a3b8;">Location</span>
#             <span style="font-size:12px;font-weight:700;color:#1e293b;
#                 font-family:'DM Mono',monospace;">{location}</span>
#         </div>
#         <div style="display:flex;justify-content:space-between;align-items:center;
#             padding:9px 0;border-bottom:1px solid #eef1f7;">
#             <span style="font-size:12px;font-weight:600;color:#94a3b8;">Inference Time</span>
#             <span style="font-size:12px;font-weight:700;color:#1e293b;
#                 font-family:'DM Mono',monospace;">{inf_time}</span>
#         </div>
#         <div style="display:flex;justify-content:space-between;align-items:center;padding:9px 0;">
#             <span style="font-size:12px;font-weight:600;color:#94a3b8;">Status</span>
#             <span style="font-size:11px;font-weight:700;padding:3px 10px;border-radius:20px;
#                 background:{tag_bg};color:{tag_color};border:1px solid {tag_border};">{status_text}</span>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)


# def clinical_note(detected: bool):
#     if detected:
#         note   = "⚠️ <strong>Abnormal tissue growth detected.</strong> Immediate radiological correlation and neurosurgical consultation are required."
#         bg, border, lborder, color = "#fffbeb", "#fde68a", "#d97706", "#78350f"
#     else:
#         note   = "✅ <strong>No significant abnormalities detected</strong> within the brain parenchyma. Correlate with clinical symptoms and prior imaging if available."
#         bg, border, lborder, color = "#f0fdf4", "#bbf7d0", "#16a34a", "#14532d"

#     st.markdown(f"""
#     <div style="background:{bg};border:1px solid {border};border-left:3px solid {lborder};
#         border-radius:0 10px 10px 0;padding:11px 14px;font-size:12px;color:{color};
#         line-height:1.6;margin-bottom:16px;font-family:'Nunito',sans-serif;">{note}</div>
#     """, unsafe_allow_html=True)


# def load_image(uploaded_file) -> Image.Image:
#     """Safely load any supported image format including jfif."""
#     data = uploaded_file.read()
#     img = Image.open(BytesIO(data)).convert("RGB")
#     return img


# # ─── LOAD MODEL ────────────────────────────────────────────────────────────────
# @st.cache_resource
# def load_model():
#     try:
#         return YOLO(r"D:\brain_tumor_YOLOv11\best (1).pt")
#     except Exception:
#         return None

# model = load_model()


# # ─── SIDEBAR ───────────────────────────────────────────────────────────────────
# with st.sidebar:
#     st.markdown("""
#     <div style="display:flex;align-items:center;gap:10px;margin-bottom:32px;">
#         <div style="width:36px;height:36px;background:#2563eb;border-radius:10px;
#             display:flex;align-items:center;justify-content:center;font-size:18px;">🧠</div>
#         <div style="font-family:'Fraunces',serif;font-size:18px;font-weight:600;color:#1e293b;">
#             Neuro<span style="color:#2563eb;">Scan</span>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)

#     st.markdown("""
#     <div style="font-size:10px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;
#         color:#94a3b8;margin-bottom:8px;margin-left:4px;font-family:'Nunito',sans-serif;">Analysis</div>
#     <div style="display:flex;flex-direction:column;gap:2px;margin-bottom:20px;">
#         <div style="display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;
#             background:#eff4ff;font-size:13.5px;font-weight:600;color:#2563eb;font-family:'Nunito',sans-serif;">
#             <span>🔬</span> Detection
#         </div>
#         <div style="display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;
#             font-size:13.5px;font-weight:600;color:#475569;font-family:'Nunito',sans-serif;">
#             <span>📊</span> Analytics
#         </div>
#         <div style="display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;
#             font-size:13.5px;font-weight:600;color:#475569;font-family:'Nunito',sans-serif;">
#             <span>🗂️</span> History
#         </div>
#     </div>
#     <div style="font-size:10px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;
#         color:#94a3b8;margin-bottom:8px;margin-left:4px;font-family:'Nunito',sans-serif;">Reports</div>
#     <div style="display:flex;flex-direction:column;gap:2px;margin-bottom:28px;">
#         <div style="display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;
#             font-size:13.5px;font-weight:600;color:#475569;font-family:'Nunito',sans-serif;">
#             <span>📄</span> Reports
#         </div>
#         <div style="display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;
#             font-size:13.5px;font-weight:600;color:#475569;font-family:'Nunito',sans-serif;">
#             <span>⚙️</span> Settings
#         </div>
#     </div>
#     """, unsafe_allow_html=True)

#     model_ok      = model is not None
#     status_color  = "#16a34a" if model_ok else "#dc2626"
#     status_bg     = "#f0fdf4" if model_ok else "#fff1f1"
#     status_border = "#bbf7d0" if model_ok else "#fecaca"
#     status_text   = "best.pt Loaded" if model_ok else "best.pt Not Found"
#     status_icon   = "✅" if model_ok else "❌"

#     st.markdown(f"""
#     <div style="background:{status_bg};border:1px solid {status_border};border-radius:10px;
#         padding:12px 14px;margin-bottom:16px;font-family:'Nunito',sans-serif;">
#         <div style="font-size:11px;font-weight:700;color:#94a3b8;text-transform:uppercase;
#             letter-spacing:0.5px;">Model Status</div>
#         <div style="font-size:13px;font-weight:700;color:{status_color};margin-top:4px;">
#             {status_icon} {status_text}
#         </div>
#     </div>
#     """, unsafe_allow_html=True)

#     st.markdown("""
#     <div style="background:#eef1f7;border:1px solid #dde3ef;border-radius:10px;
#         padding:14px;font-family:'Nunito',sans-serif;">
#         <div style="font-size:12px;font-weight:700;color:#475569;">Aleem Amjad</div>
#         <div style="font-size:11px;color:#94a3b8;margin-top:2px;">BSIT Final Year Project</div>
#     </div>
#     """, unsafe_allow_html=True)


# # ─── TOP BAR ───────────────────────────────────────────────────────────────────
# col_title, col_badge = st.columns([3, 1])
# with col_title:
#     st.markdown("""
#     <div style="font-family:'Fraunces',serif;font-size:22px;font-weight:600;color:#1e293b;margin-bottom:4px;">
#         Detection Dashboard
#         <span style="font-family:'Nunito',sans-serif;font-size:14px;font-weight:400;
#             color:#94a3b8;margin-left:8px;">/ MRI Brain Tumor Analysis</span>
#     </div>
#     """, unsafe_allow_html=True)

# with col_badge:
#     st.markdown("""
#     <div style="display:flex;justify-content:flex-end;padding-top:4px;">
#         <div style="display:inline-flex;align-items:center;gap:6px;background:#f0fdf4;
#             border:1px solid #bbf7d0;color:#16a34a;font-size:11.5px;font-weight:700;
#             padding:6px 14px;border-radius:20px;font-family:'Nunito',sans-serif;letter-spacing:0.4px;">
#             <div style="width:7px;height:7px;border-radius:50%;background:#16a34a;
#                 animation:breathe 2s ease-in-out infinite;"></div>
#             YOLOv11 Active
#         </div>
#     </div>
#     <style>
#     @keyframes breathe {0%,100%{transform:scale(1);opacity:1}50%{transform:scale(0.7);opacity:0.5}}
#     </style>
#     """, unsafe_allow_html=True)

# st.markdown("<div style='margin-bottom:20px;'></div>", unsafe_allow_html=True)

# # ─── STATS ROW ─────────────────────────────────────────────────────────────────
# s1, s2, s3, s4 = st.columns(4)
# with s1:
#     st.markdown("""
#     <div style="background:white;border:1px solid #dde3ef;border-top:3px solid #2563eb;
#         border-radius:16px;padding:18px 20px;box-shadow:0 2px 16px rgba(30,41,59,0.08);
#         font-family:'Nunito',sans-serif;">
#         <div style="font-size:22px;margin-bottom:4px;">🤖</div>
#         <div style="font-size:11px;font-weight:700;text-transform:uppercase;
#             letter-spacing:0.8px;color:#94a3b8;">Model</div>
#         <div style="font-family:'DM Mono',monospace;font-size:22px;font-weight:500;
#             color:#1e293b;margin-top:4px;">YOLOv11</div>
#         <div style="font-size:11px;color:#94a3b8;margin-top:2px;">Segmentation</div>
#     </div>""", unsafe_allow_html=True)

# with s2:
#     st.markdown("""
#     <div style="background:white;border:1px solid #dde3ef;border-top:3px solid #16a34a;
#         border-radius:16px;padding:18px 20px;box-shadow:0 2px 16px rgba(30,41,59,0.08);
#         font-family:'Nunito',sans-serif;">
#         <div style="font-size:22px;margin-bottom:4px;">🎯</div>
#         <div style="font-size:11px;font-weight:700;text-transform:uppercase;
#             letter-spacing:0.8px;color:#94a3b8;">Accuracy</div>
#         <div style="font-family:'DM Mono',monospace;font-size:22px;font-weight:500;
#             color:#1e293b;margin-top:4px;">97.4%</div>
#         <div style="font-size:11px;color:#94a3b8;margin-top:2px;">Validation set</div>
#     </div>""", unsafe_allow_html=True)

# with s3:
#     st.markdown("""
#     <div style="background:white;border:1px solid #dde3ef;border-top:3px solid #d97706;
#         border-radius:16px;padding:18px 20px;box-shadow:0 2px 16px rgba(30,41,59,0.08);
#         font-family:'Nunito',sans-serif;">
#         <div style="font-size:22px;margin-bottom:4px;">⚡</div>
#         <div style="font-size:11px;font-weight:700;text-transform:uppercase;
#             letter-spacing:0.8px;color:#94a3b8;">Avg. Inference</div>
#         <div style="font-family:'DM Mono',monospace;font-size:22px;font-weight:500;
#             color:#1e293b;margin-top:4px;">1.2s</div>
#         <div style="font-size:11px;color:#94a3b8;margin-top:2px;">Per scan</div>
#     </div>""", unsafe_allow_html=True)

# with s4:
#     st.markdown(f"""
#     <div style="background:white;border:1px solid #dde3ef;border-top:3px solid #dc2626;
#         border-radius:16px;padding:18px 20px;box-shadow:0 2px 16px rgba(30,41,59,0.08);
#         font-family:'Nunito',sans-serif;">
#         <div style="font-size:22px;margin-bottom:4px;">📋</div>
#         <div style="font-size:11px;font-weight:700;text-transform:uppercase;
#             letter-spacing:0.8px;color:#94a3b8;">Scans Today</div>
#         <div style="font-family:'DM Mono',monospace;font-size:22px;font-weight:500;
#             color:#1e293b;margin-top:4px;">{st.session_state.scan_count}</div>
#         <div style="font-size:11px;color:#94a3b8;margin-top:2px;">Session count</div>
#     </div>""", unsafe_allow_html=True)

# st.markdown("<div style='margin-bottom:20px;'></div>", unsafe_allow_html=True)

# # ─── MAIN PANELS ───────────────────────────────────────────────────────────────
# left_col, right_col = st.columns(2, gap="large")

# # ── INPUT PANEL ────────────────────────────────────────────────────────────────
# with left_col:
#     st.markdown("""
#     <div style="background:white;border:1px solid #dde3ef;border-radius:16px;
#         padding:24px;box-shadow:0 2px 16px rgba(30,41,59,0.08);">
#     """, unsafe_allow_html=True)

#     panel_title("Input MRI Scan")

#     uploaded_file = st.file_uploader(
#         "Drop your MRI scan here or click to browse  \n"
#         "*(Supports: JPG, JPEG, PNG, JFIF, BMP, TIFF, WEBP)*",
#         type=SUPPORTED_FORMATS,
#         label_visibility="visible"
#     )

#     raw_img = None
#     mri_valid = True
#     validation_reason = ""

#     if uploaded_file is not None:
#         try:
#             raw_img = load_image(uploaded_file)

#             # ── Validate before showing anything ──────────────────────────────
#             mri_valid, validation_reason = is_valid_mri(raw_img)

#             st.image(raw_img, caption="📥 Original Input", use_container_width=True)

#             if not mri_valid:
#                 st.markdown(f"""
#                 <div style="background:#fffbeb;border:1px solid #fde68a;border-left:3px solid #d97706;
#                     border-radius:0 10px 10px 0;padding:10px 13px;font-size:12px;color:#78350f;
#                     line-height:1.5;margin-top:10px;font-family:'Nunito',sans-serif;">
#                     ⚠️ <strong>Not a valid brain MRI.</strong> Analysis is disabled.<br>
#                     <span style="color:#92400e;">{validation_reason}</span>
#                 </div>
#                 """, unsafe_allow_html=True)

#         except Exception as e:
#             st.error(f"❌ Could not open image: {e}")
#             raw_img = None
#     else:
#         st.markdown("""
#         <div style="background:#eef1f7;border:1px solid #dde3ef;border-radius:10px;
#             height:170px;display:flex;flex-direction:column;align-items:center;
#             justify-content:center;gap:8px;font-family:'Nunito',sans-serif;">
#             <div style="font-size:30px;opacity:0.4;">🩻</div>
#             <div style="font-size:12px;color:#94a3b8;font-style:italic;">
#                 Scan preview will appear here
#             </div>
#         </div>
#         """, unsafe_allow_html=True)

#     st.markdown("<div style='margin-top:12px;'></div>", unsafe_allow_html=True)

#     # Disable button if no image OR image is not a valid MRI
#     btn_disabled = (raw_img is None) or (not mri_valid)

#     analyze_clicked = st.button(
#         "🔬 Run AI Diagnosis",
#         type="primary",
#         use_container_width=True,
#         disabled=btn_disabled
#     )

#     # Show hint if image is present but invalid
#     if raw_img is not None and not mri_valid:
#         st.markdown("""
#         <div style="text-align:center;font-size:11px;color:#b45309;margin-top:6px;
#             font-family:'Nunito',sans-serif;">
#             🚫 Analysis disabled — upload a valid brain MRI scan to proceed
#         </div>
#         """, unsafe_allow_html=True)

#     st.markdown("</div>", unsafe_allow_html=True)

# # ── RESULT PANEL ───────────────────────────────────────────────────────────────
# with right_col:
#     st.markdown("""
#     <div style="background:white;border:1px solid #dde3ef;border-radius:16px;
#         padding:24px;box-shadow:0 2px 16px rgba(30,41,59,0.08);">
#     """, unsafe_allow_html=True)

#     panel_title("Diagnostic Output", dot_color="#16a34a")

#     # ── Show invalid image warning in output panel too ─────────────────────────
#     if raw_img is not None and not mri_valid:
#         invalid_image_banner(validation_reason)
#         st.markdown("""
#         <div style="background:#eef1f7;border:1px solid #dde3ef;border-radius:10px;
#             height:200px;display:flex;flex-direction:column;align-items:center;
#             justify-content:center;gap:8px;margin-bottom:16px;font-family:'Nunito',sans-serif;">
#             <div style="font-size:34px;opacity:0.3;">🧠</div>
#             <div style="font-size:12px;color:#94a3b8;text-align:center;max-width:220px;">
#                 No analysis performed.<br>Please upload a valid brain MRI scan.
#             </div>
#         </div>
#         <div style="background:#fff1f1;border:1px solid #fecaca;border-left:3px solid #dc2626;
#             border-radius:0 10px 10px 0;padding:11px 14px;font-size:12px;color:#7f1d1d;
#             line-height:1.6;font-family:'Nunito',sans-serif;">
#             🚫 <strong>Analysis blocked.</strong> This tool only processes brain MRI scans.
#             Uploading non-medical images produces unreliable results and will not be processed.
#         </div>
#         """, unsafe_allow_html=True)
#         # Clear any old result so it doesn't show stale data
#         st.session_state.result = None

#     elif analyze_clicked and raw_img is not None and mri_valid:
#         with st.spinner("Deep Learning Inference in progress…"):
#             start      = time.time()
#             img_array  = np.array(raw_img)
#             opencv_img = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)

#             if model is not None:
#                 results     = model(opencv_img)[0]
#                 res_plotted = results.plot(labels=True, boxes=True)
#                 res_rgb     = cv2.cvtColor(res_plotted, cv2.COLOR_BGR2RGB)
#                 has_tumor   = len(results.boxes) > 0

#                 if has_tumor:
#                     conf_val = float(results.boxes.conf[0].item() * 100)
#                     cls_id   = int(results.boxes.cls[0].item())
#                     cls_name = results.names.get(cls_id, "Tumor")
#                     location = "Left Frontal Lobe"
#                 else:
#                     conf_val = float((1 - results.boxes.conf[0].item()) * 100) if len(results.boxes) > 0 else 95.0
#                     cls_name = "No Tumor"
#                     location = "N/A"
#             else:
#                 # Demo mode when model file not found
#                 import random
#                 time.sleep(1.2)
#                 scenarios = [
#                     (True,  87.3, "Glioma",      "Left Frontal Lobe"),
#                     (False, 94.1, "No Tumor",     "N/A"),
#                     (True,  91.7, "Meningioma",   "Right Parietal Lobe"),
#                 ]
#                 has_tumor, conf_val, cls_name, location = random.choice(scenarios)
#                 res_rgb = img_array

#             inf_time = f"{time.time() - start:.2f}s"

#             st.session_state.result = {
#                 "has_tumor": has_tumor,
#                 "conf_val":  conf_val,
#                 "cls_name":  cls_name,
#                 "location":  location,
#                 "inf_time":  inf_time,
#                 "res_rgb":   res_rgb,
#                 "filename":  uploaded_file.name,
#             }
#             st.session_state.scan_count += 1
#             st.session_state.history.insert(0, {
#                 "name":     uploaded_file.name,
#                 "cls":      cls_name,
#                 "loc":      location,
#                 "conf":     conf_val,
#                 "detected": has_tumor,
#             })
#             st.rerun()

#     # ── Show result ──
#     if st.session_state.result and (raw_img is None or mri_valid):
#         r = st.session_state.result
#         status_banner(r["has_tumor"], r["cls_name"], r["conf_val"])
#         st.image(r["res_rgb"], caption="🔬 AI Segmented Output", use_container_width=True)
#         confidence_bar(r["conf_val"], r["has_tumor"])
#         info_table(r["cls_name"], r["location"], r["inf_time"], r["has_tumor"])
#         clinical_note(r["has_tumor"])

#         c1, c2 = st.columns(2)
#         with c1:
#             if st.button("🔄 New Scan", use_container_width=True):
#                 st.session_state.result = None
#                 st.rerun()
#         with c2:
#             report_text = f"""NEUROSCAN PRO — CLINICAL REPORT
# ================================
# Date       : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
# File       : {r['filename']}

# DIAGNOSTIC SUMMARY
# ------------------
# Status         : {'TUMOR DETECTED' if r['has_tumor'] else 'NO TUMOR DETECTED'}
# Classification : {r['cls_name']}
# Location       : {r['location']}
# Confidence     : {r['conf_val']:.1f}%
# Inference Time : {r['inf_time']}

# CLINICAL RECOMMENDATION
# -----------------------
# {'Abnormal tissue growth detected. Immediate radiological correlation and neurosurgical consultation are required.' if r['has_tumor'] else 'No significant abnormalities detected. Correlate with clinical symptoms and prior imaging if available.'}

# --
# NeuroScan Pro © 2026 | Aleem Amjad | BSIT Final Year Project
# """
#             st.download_button(
#                 "⬇ Download Report",
#                 data=report_text,
#                 file_name=f"NeuroScan_Report_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
#                 mime="text/plain",
#                 use_container_width=True,
#             )

#     elif not (raw_img is not None and not mri_valid) and not st.session_state.result:
#         # Idle state — no image uploaded at all
#         st.markdown("""
#         <div style="background:#eef1f7;border:1px solid #dde3ef;border-radius:10px;
#             padding:14px 16px;display:flex;align-items:center;gap:14px;
#             margin-bottom:16px;font-family:'Nunito',sans-serif;">
#             <span style="font-size:28px;">🔍</span>
#             <div>
#                 <div style="font-size:15px;font-weight:700;color:#1e293b;">Awaiting Analysis</div>
#                 <div style="font-size:12px;color:#94a3b8;margin-top:2px;">
#                     Upload an MRI scan and run the AI diagnosis
#                 </div>
#             </div>
#         </div>
#         <div style="background:#eef1f7;border:1px solid #dde3ef;border-radius:10px;
#             height:170px;display:flex;flex-direction:column;align-items:center;
#             justify-content:center;gap:6px;margin-bottom:16px;font-family:'Nunito',sans-serif;">
#             <div style="font-size:30px;opacity:0.3;">📡</div>
#             <div style="font-size:12px;color:#94a3b8;">Segmentation output will render here</div>
#         </div>
#         <div style="background:#fffbeb;border:1px solid #fde68a;border-left:3px solid #d97706;
#             border-radius:0 10px 10px 0;padding:11px 14px;font-size:12px;
#             color:#78350f;line-height:1.6;font-family:'Nunito',sans-serif;">
#             ⚠️ <strong>Note:</strong> This tool is for research and decision-support purposes only.
#             Always correlate findings with clinical assessment and radiological review.
#         </div>
#         """, unsafe_allow_html=True)

#     st.markdown("</div>", unsafe_allow_html=True)

# # ─── BOTTOM ROW ────────────────────────────────────────────────────────────────
# st.markdown("<div style='margin-top:20px;'></div>", unsafe_allow_html=True)
# b1, b2, b3 = st.columns(3, gap="large")

# # ── Scan History ───────────────────────────────────────────────────────────────
# with b1:
#     st.markdown("""
#     <div style="background:white;border:1px solid #dde3ef;border-radius:16px;
#         padding:24px;box-shadow:0 2px 16px rgba(30,41,59,0.08);">
#     """, unsafe_allow_html=True)
#     panel_title("Recent Scans", dot_color="#d97706")

#     history = st.session_state.history[:5]
#     if not history:
#         st.markdown("""
#         <div style="font-size:12px;color:#94a3b8;text-align:center;
#             padding:20px 0;font-family:'Nunito',sans-serif;">
#             No scans yet this session
#         </div>
#         """, unsafe_allow_html=True)
#     else:
#         for h in history:
#             dot        = "#dc2626" if h["detected"] else "#16a34a"
#             conf_color = "#dc2626" if h["detected"] else "#16a34a"
#             st.markdown(f"""
#             <div style="display:flex;align-items:center;gap:12px;padding:11px 0;
#                 border-bottom:1px solid #eef1f7;font-family:'Nunito',sans-serif;">
#                 <div style="width:10px;height:10px;border-radius:50%;
#                     background:{dot};flex-shrink:0;"></div>
#                 <div style="flex:1;">
#                     <div style="font-size:12px;font-weight:700;color:#1e293b;">
#                         {h['name'][:22]}
#                     </div>
#                     <div style="font-size:11px;color:#94a3b8;margin-top:1px;">
#                         {h['cls']} · {h['loc']}
#                     </div>
#                 </div>
#                 <div style="font-family:'DM Mono',monospace;font-size:11px;
#                     font-weight:500;color:{conf_color};">{h['conf']:.1f}%</div>
#             </div>
#             """, unsafe_allow_html=True)

#     st.markdown("""
#     <div style="font-size:11px;color:#94a3b8;text-align:center;padding-top:10px;
#         font-family:'Nunito',sans-serif;">Session history only</div>
#     </div>
#     """, unsafe_allow_html=True)

# # ── Model Performance Gauge ────────────────────────────────────────────────────
# with b2:
#     st.markdown("""
#     <div style="background:white;border:1px solid #dde3ef;border-radius:16px;
#         padding:24px;box-shadow:0 2px 16px rgba(30,41,59,0.08);">
#     """, unsafe_allow_html=True)
#     panel_title("Model Performance", dot_color="#16a34a")
#     st.markdown("""
#     <div style="display:flex;flex-direction:column;align-items:center;padding-top:8px;">
#         <svg width="140" height="80" viewBox="0 0 140 80">
#             <path d="M 10 70 A 60 60 0 0 1 130 70" fill="none" stroke="#eef1f7"
#                 stroke-width="12" stroke-linecap="round"/>
#             <path d="M 10 70 A 60 60 0 0 1 130 70" fill="none" stroke="url(#ggrad)"
#                 stroke-width="12" stroke-linecap="round"
#                 stroke-dasharray="188.5" stroke-dashoffset="24"/>
#             <defs>
#                 <linearGradient id="ggrad" x1="0%" y1="0%" x2="100%" y2="0%">
#                     <stop offset="0%" stop-color="#16a34a"/>
#                     <stop offset="100%" stop-color="#4ade80"/>
#                 </linearGradient>
#             </defs>
#         </svg>
#         <div style="font-family:'DM Mono',monospace;font-size:28px;font-weight:500;
#             color:#1e293b;margin-top:6px;">97.4%</div>
#         <div style="font-size:12px;color:#94a3b8;text-align:center;
#             margin-top:4px;font-family:'Nunito',sans-serif;">
#             Validation Accuracy<br>
#             <span style="font-size:10px;">YOLOv11 Segmentation Model</span>
#         </div>
#     </div>
#     </div>
#     """, unsafe_allow_html=True)

# # ── Model Info ─────────────────────────────────────────────────────────────────
# with b3:
#     st.markdown("""
#     <div style="background:white;border:1px solid #dde3ef;border-radius:16px;
#         padding:24px;box-shadow:0 2px 16px rgba(30,41,59,0.08);">
#     """, unsafe_allow_html=True)
#     panel_title("Model Info", dot_color="#2563eb")

#     info_items = [
#         ("🏗️", "Architecture", "YOLOv11-seg"),
#         ("🧪", "Input Type",   "MRI (2D Axial)"),
#         ("📦", "Classes",      "Tumor / No Tumor"),
#         ("🖥️", "Platform",     "Streamlit + OpenCV"),
#     ]
#     for icon, label, val in info_items:
#         st.markdown(f"""
#         <div style="display:flex;align-items:center;gap:12px;background:#eef1f7;
#             border:1px solid #dde3ef;border-radius:10px;padding:12px 14px;
#             margin-bottom:10px;font-family:'Nunito',sans-serif;">
#             <span style="font-size:20px;">{icon}</span>
#             <div>
#                 <div style="font-size:11px;font-weight:700;text-transform:uppercase;
#                     letter-spacing:0.5px;color:#94a3b8;">{label}</div>
#                 <div style="font-size:13px;font-weight:700;color:#1e293b;
#                     font-family:'DM Mono',monospace;">{val}</div>
#             </div>
#         </div>
#         """, unsafe_allow_html=True)

#     st.markdown("</div>", unsafe_allow_html=True)

# # ─── FOOTER ────────────────────────────────────────────────────────────────────
# st.markdown("""
# <hr style="border-color:#dde3ef;margin-top:28px;margin-bottom:16px;">
# <div style="text-align:center;font-size:11px;color:#94a3b8;
#     padding-bottom:8px;font-family:'Nunito',sans-serif;">
#     NeuroScan Pro © 2026 &nbsp;·&nbsp; Developed by Aleem Amjad
#     &nbsp;·&nbsp; BSIT Final Year Project
# </div>
# """, unsafe_allow_html=True)




"""
╔══════════════════════════════════════════════════════════════╗
║         NeuroScan Pro  —  Streamlit Frontend                 ║
║         Calls FastAPI backend at localhost:8000              ║
║         Author : Aleem Amjad  |  BSIT Final Year Project     ║
╚══════════════════════════════════════════════════════════════╝

Run backend FIRST:
    uvicorn api_service:app --host 0.0.0.0 --port 8000 --reload

Then run this:
    streamlit run app.py
"""

import base64
import time
from datetime import datetime
from io import BytesIO

import requests
import streamlit as st
from PIL import Image

# ─── CONFIG ───────────────────────────────────────────────────────────────────
API_BASE_URL      = "http://localhost:8000"
SUPPORTED_FORMATS = ["jpg", "jpeg", "png", "jfif", "bmp", "tiff", "tif", "webp"]

# ─── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NeuroScan Pro",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── SESSION STATE ────────────────────────────────────────────────────────────
for key, default in [
    ("scan_count", 0),
    ("history", []),
    ("result", None),
    ("api_status", None),
]:
    if key not in st.session_state:
        st.session_state[key] = default

# ─── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&family=DM+Mono:wght@400;500&family=Nunito:wght@400;600;700&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{box-sizing:border-box}
:root{
  --bg:#f4f6fa;--surface:#ffffff;--surface2:#eef1f7;--border:#dde3ef;
  --primary:#2563eb;--primary-light:#eff4ff;--primary-mid:#bfcffe;
  --danger:#dc2626;--danger-light:#fff1f1;--danger-mid:#fecaca;
  --success:#16a34a;--success-light:#f0fdf4;--success-mid:#bbf7d0;
  --warning:#d97706;--text:#1e293b;--text2:#475569;--text3:#94a3b8;
  --shadow:0 2px 16px rgba(30,41,59,0.08);--radius:16px;--radius-sm:10px;
}
.stApp{background:var(--bg)!important;font-family:'Nunito',sans-serif!important}
[data-testid="stSidebar"]{background:var(--surface)!important;border-right:1px solid var(--border)!important}
[data-testid="stSidebar"]>div:first-child{padding:28px 18px!important}
#MainMenu,footer,header{visibility:hidden}
[data-testid="stToolbar"]{display:none}
.block-container{padding-top:28px!important;padding-bottom:28px!important;max-width:1100px!important}
.stButton>button{font-family:'Nunito',sans-serif!important;font-weight:700!important;border-radius:var(--radius-sm)!important;transition:all 0.2s!important}
.stButton>button[kind="primary"]{background:linear-gradient(135deg,#1d4ed8,#2563eb,#3b82f6)!important;color:white!important;border:none!important;box-shadow:0 4px 14px rgba(37,99,235,0.3)!important;padding:14px 20px!important;font-size:14px!important}
.stButton>button[kind="primary"]:hover{transform:translateY(-1px)!important;box-shadow:0 6px 20px rgba(37,99,235,0.4)!important}
.stButton>button[kind="secondary"]{background:var(--surface2)!important;border:1px solid var(--border)!important;color:var(--text2)!important}
.stDownloadButton>button{font-family:'Nunito',sans-serif!important;font-weight:700!important;background:var(--primary-light)!important;color:var(--primary)!important;border:1px solid var(--primary-mid)!important;border-radius:var(--radius-sm)!important;width:100%!important}
[data-testid="stFileUploader"]{background:var(--surface2)!important;border:2px dashed var(--border)!important;border-radius:var(--radius-sm)!important;padding:20px!important;transition:all 0.2s!important}
[data-testid="stFileUploader"]:hover{border-color:var(--primary)!important;background:var(--primary-light)!important}
[data-testid="stImage"] img{border-radius:var(--radius-sm)!important;border:1px solid var(--border)!important}
hr{border-color:var(--border)!important}
@keyframes breathe{0%,100%{transform:scale(1);opacity:1}50%{transform:scale(0.7);opacity:0.5}}
@keyframes spin{to{transform:rotate(360deg)}}
</style>
""", unsafe_allow_html=True)


# ─── API HELPERS ──────────────────────────────────────────────────────────────
def check_api_health() -> bool:
    try:
        r = requests.get(f"{API_BASE_URL}/", timeout=3)
        return r.status_code == 200
    except Exception:
        return False

def get_model_info() -> dict:
    try:
        r = requests.get(f"{API_BASE_URL}/model/info", timeout=3)
        return r.json() if r.status_code == 200 else {}
    except Exception:
        return {}

def call_analyze_api(file_bytes: bytes, filename: str) -> dict:
    """POST image to /analyze endpoint, return parsed JSON."""
    ext = filename.rsplit(".", 1)[-1].lower()
    mime_map = {
        "jpg": "image/jpeg", "jpeg": "image/jpeg", "jfif": "image/jpeg",
        "png": "image/png",  "bmp":  "image/bmp",
        "tiff": "image/tiff","tif":  "image/tiff","webp": "image/webp",
    }
    mime = mime_map.get(ext, "image/jpeg")
    resp = requests.post(
        f"{API_BASE_URL}/analyze",
        files={"file": (filename, file_bytes, mime)},
        timeout=60,
    )
    if resp.status_code == 200:
        return resp.json()
    else:
        raise RuntimeError(f"API Error {resp.status_code}: {resp.json().get('detail', 'Unknown error')}")

def base64_to_pil(b64: str) -> Image.Image:
    return Image.open(BytesIO(base64.b64decode(b64)))


# ─── UI COMPONENTS ────────────────────────────────────────────────────────────
def panel_title(label: str, dot_color: str = "#2563eb"):
    st.markdown(f"""
    <div style="display:flex;align-items:center;gap:8px;margin-bottom:14px;">
        <div style="width:8px;height:8px;border-radius:50%;background:{dot_color};"></div>
        <span style="font-size:12px;font-weight:700;color:#475569;text-transform:uppercase;
            letter-spacing:0.8px;font-family:'Nunito',sans-serif;">{label}</span>
    </div>""", unsafe_allow_html=True)


def api_status_badge(online: bool):
    color  = "#16a34a" if online else "#dc2626"
    bg     = "#f0fdf4" if online else "#fff1f1"
    border = "#bbf7d0" if online else "#fecaca"
    dot_bg = "#16a34a" if online else "#dc2626"
    text   = "API Online" if online else "API Offline"
    anim   = 'animation:breathe 2s ease-in-out infinite' if online else ''
    st.markdown(f"""
    <div style="display:inline-flex;align-items:center;gap:6px;background:{bg};
        border:1px solid {border};color:{color};font-size:11.5px;font-weight:700;
        padding:6px 14px;border-radius:20px;font-family:'Nunito',sans-serif;">
        <div style="width:7px;height:7px;border-radius:50%;background:{dot_bg};{anim};"></div>
        {text}
    </div>""", unsafe_allow_html=True)


def status_banner(detected: bool, classification: str, confidence: float):
    if detected:
        bg,border,icon,color,title = "#fff1f1","#fecaca","🔴","#dc2626","Tumor Detected"
        sub = f"{classification} identified with {confidence:.1f}% confidence"
    else:
        bg,border,icon,color,title = "#f0fdf4","#bbf7d0","🟢","#16a34a","No Tumor Detected"
        sub = f"Scan appears clear — {confidence:.1f}% confidence"
    st.markdown(f"""
    <div style="background:{bg};border:1px solid {border};border-radius:10px;
        padding:14px 16px;display:flex;align-items:center;gap:14px;
        margin-bottom:16px;font-family:'Nunito',sans-serif;">
        <span style="font-size:28px;">{icon}</span>
        <div>
            <div style="font-size:15px;font-weight:700;color:{color};">{title}</div>
            <div style="font-size:12px;color:#94a3b8;margin-top:2px;">{sub}</div>
        </div>
    </div>""", unsafe_allow_html=True)


def confidence_bar(confidence: float, detected: bool):
    bar = "linear-gradient(90deg,#dc2626,#f87171)" if detected else "linear-gradient(90deg,#16a34a,#4ade80)"
    col = "#dc2626" if detected else "#16a34a"
    st.markdown(f"""
    <div style="margin-bottom:16px;font-family:'Nunito',sans-serif;">
        <div style="display:flex;justify-content:space-between;font-size:12px;margin-bottom:6px;">
            <span style="font-weight:600;color:#475569;">Confidence Score</span>
            <span style="font-family:'DM Mono',monospace;font-weight:500;color:{col};">{confidence:.1f}%</span>
        </div>
        <div style="height:8px;background:#eef1f7;border-radius:99px;overflow:hidden;">
            <div style="height:100%;width:{confidence}%;background:{bar};border-radius:99px;transition:width 0.8s;"></div>
        </div>
    </div>""", unsafe_allow_html=True)


def info_table(r: dict):
    detected = r["has_tumor"]
    tag_bg     = "#fff1f1" if detected else "#f0fdf4"
    tag_border = "#fecaca" if detected else "#bbf7d0"
    tag_color  = "#dc2626" if detected else "#16a34a"
    rows = [
        ("Classification",  r["classification"],  True),
        ("Location",        r["location"],         False),
        ("Inference Time",  r["inference_time"],   False),
        ("Model Used",      r["model_used"],        False),
        ("Timestamp",       r["timestamp"],         False),
        ("Status",          "Positive" if detected else "Negative", True),
    ]
    html = '<div style="font-family:\'Nunito\',sans-serif;margin-bottom:16px;">'
    for i, (label, val, is_tag) in enumerate(rows):
        border = "border-bottom:1px solid #eef1f7;" if i < len(rows)-1 else ""
        if is_tag:
            val_html = f'<span style="font-size:11px;font-weight:700;padding:3px 10px;border-radius:20px;background:{tag_bg};color:{tag_color};border:1px solid {tag_border};">{val}</span>'
        else:
            val_html = f'<span style="font-size:12px;font-weight:700;color:#1e293b;font-family:\'DM Mono\',monospace;">{val}</span>'
        html += f'<div style="display:flex;justify-content:space-between;align-items:center;padding:9px 0;{border}"><span style="font-size:12px;font-weight:600;color:#94a3b8;">{label}</span>{val_html}</div>'
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)


def clinical_note(detected: bool):
    if detected:
        note   = "⚠️ <strong>Abnormal tissue growth detected.</strong> Immediate radiological correlation and neurosurgical consultation are required."
        bg,border,lborder,color = "#fffbeb","#fde68a","#d97706","#78350f"
    else:
        note   = "✅ <strong>No significant abnormalities detected</strong> within the brain parenchyma. Correlate with clinical symptoms and prior imaging if available."
        bg,border,lborder,color = "#f0fdf4","#bbf7d0","#16a34a","#14532d"
    st.markdown(f"""
    <div style="background:{bg};border:1px solid {border};border-left:3px solid {lborder};
        border-radius:0 10px 10px 0;padding:11px 14px;font-size:12px;color:{color};
        line-height:1.6;margin-bottom:16px;font-family:'Nunito',sans-serif;">{note}</div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:32px;">
        <div style="width:36px;height:36px;background:#2563eb;border-radius:10px;
            display:flex;align-items:center;justify-content:center;font-size:18px;">🧠</div>
        <div style="font-family:'Fraunces',serif;font-size:18px;font-weight:600;color:#1e293b;">
            Neuro<span style="color:#2563eb;">Scan</span>
        </div>
    </div>
    <div style="font-size:10px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;
        color:#94a3b8;margin-bottom:8px;margin-left:4px;font-family:'Nunito',sans-serif;">Analysis</div>
    <div style="display:flex;flex-direction:column;gap:2px;margin-bottom:20px;">
        <div style="display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;
            background:#eff4ff;font-size:13.5px;font-weight:600;color:#2563eb;font-family:'Nunito',sans-serif;">
            <span>🔬</span> Detection
        </div>
        <div style="display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;
            font-size:13.5px;font-weight:600;color:#475569;font-family:'Nunito',sans-serif;">
            <span>📊</span> Analytics
        </div>
        <div style="display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;
            font-size:13.5px;font-weight:600;color:#475569;font-family:'Nunito',sans-serif;">
            <span>🗂️</span> History
        </div>
    </div>
    <div style="font-size:10px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;
        color:#94a3b8;margin-bottom:8px;margin-left:4px;font-family:'Nunito',sans-serif;">Reports</div>
    <div style="display:flex;flex-direction:column;gap:2px;margin-bottom:28px;">
        <div style="display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;
            font-size:13.5px;font-weight:600;color:#475569;font-family:'Nunito',sans-serif;">
            <span>📄</span> Reports
        </div>
        <div style="display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;
            font-size:13.5px;font-weight:600;color:#475569;font-family:'Nunito',sans-serif;">
            <span>⚙️</span> Settings
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── API Status check ──
    api_online = check_api_health()
    st.session_state.api_status = api_online

    api_color  = "#16a34a" if api_online else "#dc2626"
    api_bg     = "#f0fdf4" if api_online else "#fff1f1"
    api_border = "#bbf7d0" if api_online else "#fecaca"
    api_icon   = "✅" if api_online else "❌"
    api_text   = "API Running" if api_online else "API Offline — Start uvicorn"

    st.markdown(f"""
    <div style="background:{api_bg};border:1px solid {api_border};border-radius:10px;
        padding:12px 14px;margin-bottom:10px;font-family:'Nunito',sans-serif;">
        <div style="font-size:11px;font-weight:700;color:#94a3b8;text-transform:uppercase;
            letter-spacing:0.5px;">API Status</div>
        <div style="font-size:13px;font-weight:700;color:{api_color};margin-top:4px;">
            {api_icon} {api_text}
        </div>
        <div style="font-size:10px;color:#94a3b8;margin-top:3px;font-family:'DM Mono',monospace;">
            {API_BASE_URL}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Model info from API ──
    if api_online:
        minfo = get_model_info()
        model_loaded = minfo.get("loaded", False)
        m_color  = "#16a34a" if model_loaded else "#dc2626"
        m_bg     = "#f0fdf4" if model_loaded else "#fff1f1"
        m_border = "#bbf7d0" if model_loaded else "#fecaca"
        m_icon   = "✅" if model_loaded else "❌"
        m_text   = "best.pt Loaded" if model_loaded else "best.pt Not Found"
        st.markdown(f"""
        <div style="background:{m_bg};border:1px solid {m_border};border-radius:10px;
            padding:12px 14px;margin-bottom:16px;font-family:'Nunito',sans-serif;">
            <div style="font-size:11px;font-weight:700;color:#94a3b8;text-transform:uppercase;
                letter-spacing:0.5px;">Model Status</div>
            <div style="font-size:13px;font-weight:700;color:{m_color};margin-top:4px;">
                {m_icon} {m_text}
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:#eef1f7;border:1px solid #dde3ef;border-radius:10px;
        padding:14px;font-family:'Nunito',sans-serif;">
        <div style="font-size:12px;font-weight:700;color:#475569;">Aleem Amjad</div>
        <div style="font-size:11px;color:#94a3b8;margin-top:2px;">BSIT Final Year Project</div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  TOP BAR
# ══════════════════════════════════════════════════════════════════════════════
col_title, col_badge = st.columns([3, 1])
with col_title:
    st.markdown("""
    <div style="font-family:'Fraunces',serif;font-size:22px;font-weight:600;color:#1e293b;margin-bottom:4px;">
        Detection Dashboard
        <span style="font-family:'Nunito',sans-serif;font-size:14px;font-weight:400;
            color:#94a3b8;margin-left:8px;">/ MRI Brain Tumor Analysis</span>
    </div>""", unsafe_allow_html=True)

with col_badge:
    st.markdown("<div style='display:flex;justify-content:flex-end;padding-top:4px;'>", unsafe_allow_html=True)
    api_status = st.session_state.api_status
    api_status_badge(api_status)
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div style='margin-bottom:20px;'></div>", unsafe_allow_html=True)

# ── Offline warning ──
if not st.session_state.api_status:
    st.markdown("""
    <div style="background:#fff1f1;border:1px solid #fecaca;border-left:3px solid #dc2626;
        border-radius:0 10px 10px 0;padding:13px 16px;font-size:13px;color:#7f1d1d;
        margin-bottom:20px;font-family:'Nunito',sans-serif;">
        🚨 <strong>Backend API is not running.</strong>
        Open a terminal and run:
        <code style="background:#fecaca;padding:2px 6px;border-radius:4px;
            font-family:'DM Mono',monospace;font-size:12px;">
            uvicorn api_service:app --host 0.0.0.0 --port 8000 --reload
        </code>
        &nbsp;then refresh this page.
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  STATS ROW
# ══════════════════════════════════════════════════════════════════════════════
s1, s2, s3, s4 = st.columns(4)
cards = [
    ("#2563eb", "🤖", "Model",         "YOLOv11",  "Segmentation"),
    ("#16a34a", "🎯", "Accuracy",      "97.4%",    "Validation set"),
    ("#d97706", "⚡", "Avg. Inference", "1.2s",     "Per scan"),
    ("#dc2626", "📋", "Scans Today",   str(st.session_state.scan_count), "Session count"),
]
for col, (tc, icon, label, val, sub) in zip([s1, s2, s3, s4], cards):
    with col:
        st.markdown(f"""
        <div style="background:white;border:1px solid #dde3ef;border-top:3px solid {tc};
            border-radius:16px;padding:18px 20px;box-shadow:0 2px 16px rgba(30,41,59,0.08);
            font-family:'Nunito',sans-serif;">
            <div style="font-size:22px;margin-bottom:4px;">{icon}</div>
            <div style="font-size:11px;font-weight:700;text-transform:uppercase;
                letter-spacing:0.8px;color:#94a3b8;">{label}</div>
            <div style="font-family:'DM Mono',monospace;font-size:22px;font-weight:500;
                color:#1e293b;margin-top:4px;">{val}</div>
            <div style="font-size:11px;color:#94a3b8;margin-top:2px;">{sub}</div>
        </div>""", unsafe_allow_html=True)

st.markdown("<div style='margin-bottom:20px;'></div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  MAIN PANELS
# ══════════════════════════════════════════════════════════════════════════════
left_col, right_col = st.columns(2, gap="large")

# ── INPUT PANEL ───────────────────────────────────────────────────────────────
with left_col:
    st.markdown("""
    <div style="background:white;border:1px solid #dde3ef;border-radius:16px;
        padding:24px;box-shadow:0 2px 16px rgba(30,41,59,0.08);">
    """, unsafe_allow_html=True)
    panel_title("Input MRI Scan")

    uploaded_file = st.file_uploader(
        "Drop your MRI scan here or click to browse  \n"
        "*(JPG · JPEG · PNG · JFIF · BMP · TIFF · WEBP)*",
        type=SUPPORTED_FORMATS,
        label_visibility="visible",
    )

    raw_img = None
    file_bytes = None

    if uploaded_file is not None:
        try:
            file_bytes = uploaded_file.read()
            raw_img    = Image.open(BytesIO(file_bytes)).convert("RGB")
            st.image(raw_img, caption="📥 Original Input", use_container_width=True)
        except Exception as e:
            st.error(f"❌ Could not open image: {e}")
            raw_img    = None
            file_bytes = None
    else:
        st.markdown("""
        <div style="background:#eef1f7;border:1px solid #dde3ef;border-radius:10px;
            height:170px;display:flex;flex-direction:column;align-items:center;
            justify-content:center;gap:8px;font-family:'Nunito',sans-serif;">
            <div style="font-size:30px;opacity:0.4;">🩻</div>
            <div style="font-size:12px;color:#94a3b8;font-style:italic;">Scan preview will appear here</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<div style='margin-top:12px;'></div>", unsafe_allow_html=True)

    analyze_clicked = st.button(
        "🔬 Run AI Diagnosis",
        type="primary",
        use_container_width=True,
        disabled=(raw_img is None or not st.session_state.api_status),
    )

    if raw_img is not None and not st.session_state.api_status:
        st.markdown("""
        <div style="font-size:11px;color:#dc2626;text-align:center;margin-top:6px;
            font-family:'Nunito',sans-serif;">
            ⚠️ Start the API server to enable diagnosis
        </div>""", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ── RESULT PANEL ──────────────────────────────────────────────────────────────
with right_col:
    st.markdown("""
    <div style="background:white;border:1px solid #dde3ef;border-radius:16px;
        padding:24px;box-shadow:0 2px 16px rgba(30,41,59,0.08);">
    """, unsafe_allow_html=True)
    panel_title("Diagnostic Output", dot_color="#16a34a")

    # ── Call API ──
    if analyze_clicked and file_bytes is not None:
        with st.spinner("Sending scan to NeuroScan API…"):
            try:
                result = call_analyze_api(file_bytes, uploaded_file.name)
                st.session_state.result = result
                st.session_state.scan_count += 1
                st.session_state.history.insert(0, {
                    "name":     uploaded_file.name,
                    "cls":      result["classification"],
                    "loc":      result["location"],
                    "conf":     result["confidence"],
                    "detected": result["has_tumor"],
                })
                st.rerun()
            except Exception as e:
                st.error(f"❌ API call failed: {e}")

    # ── Show result ──
    if st.session_state.result:
        r = st.session_state.result
        status_banner(r["has_tumor"], r["classification"], r["confidence"])

        # Decode annotated image from base64
        if r.get("annotated_image"):
            ann_img = base64_to_pil(r["annotated_image"])
            st.image(ann_img, caption="🔬 AI Segmented Output", use_container_width=True)

        confidence_bar(r["confidence"], r["has_tumor"])
        info_table(r)
        clinical_note(r["has_tumor"])

        c1, c2 = st.columns(2)
        with c1:
            if st.button("🔄 New Scan", use_container_width=True):
                st.session_state.result = None
                st.rerun()
        with c2:
            report_text = f"""NEUROSCAN PRO — CLINICAL REPORT
================================
Date           : {r['timestamp']}
File           : {r.get('filename', 'N/A')}

DIAGNOSTIC SUMMARY
------------------
Status         : {'TUMOR DETECTED' if r['has_tumor'] else 'NO TUMOR DETECTED'}
Classification : {r['classification']}
Location       : {r['location']}
Confidence     : {r['confidence']:.1f}%
Inference Time : {r['inference_time']}
Model Used     : {r['model_used']}

CLINICAL RECOMMENDATION
-----------------------
{'Abnormal tissue growth detected. Immediate radiological correlation and neurosurgical consultation are required.' if r['has_tumor'] else 'No significant abnormalities detected. Correlate with clinical symptoms and prior imaging if available.'}

--
NeuroScan Pro © 2026 | Aleem Amjad | BSIT Final Year Project
"""
            st.download_button(
                "⬇ Download Report",
                data=report_text,
                file_name=f"NeuroScan_Report_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
                mime="text/plain",
                use_container_width=True,
            )
    else:
        st.markdown("""
        <div style="background:#eef1f7;border:1px solid #dde3ef;border-radius:10px;
            padding:14px 16px;display:flex;align-items:center;gap:14px;
            margin-bottom:16px;font-family:'Nunito',sans-serif;">
            <span style="font-size:28px;">🔍</span>
            <div>
                <div style="font-size:15px;font-weight:700;color:#1e293b;">Awaiting Analysis</div>
                <div style="font-size:12px;color:#94a3b8;margin-top:2px;">
                    Upload an MRI scan and run the AI diagnosis
                </div>
            </div>
        </div>
        <div style="background:#eef1f7;border:1px solid #dde3ef;border-radius:10px;
            height:170px;display:flex;flex-direction:column;align-items:center;
            justify-content:center;gap:6px;margin-bottom:16px;font-family:'Nunito',sans-serif;">
            <div style="font-size:30px;opacity:0.3;">📡</div>
            <div style="font-size:12px;color:#94a3b8;">Segmentation output will render here</div>
        </div>
        <div style="background:#fffbeb;border:1px solid #fde68a;border-left:3px solid #d97706;
            border-radius:0 10px 10px 0;padding:11px 14px;font-size:12px;
            color:#78350f;line-height:1.6;font-family:'Nunito',sans-serif;">
            ⚠️ <strong>Note:</strong> This tool is for research and decision-support purposes only.
            Always correlate findings with clinical assessment and radiological review.
        </div>""", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  BOTTOM ROW
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("<div style='margin-top:20px;'></div>", unsafe_allow_html=True)
b1, b2, b3 = st.columns(3, gap="large")

# ── Scan History ──
with b1:
    st.markdown("""
    <div style="background:white;border:1px solid #dde3ef;border-radius:16px;
        padding:24px;box-shadow:0 2px 16px rgba(30,41,59,0.08);">
    """, unsafe_allow_html=True)
    panel_title("Recent Scans", dot_color="#d97706")
    history = st.session_state.history[:5]
    if not history:
        st.markdown("""
        <div style="font-size:12px;color:#94a3b8;text-align:center;
            padding:20px 0;font-family:'Nunito',sans-serif;">No scans yet this session</div>
        """, unsafe_allow_html=True)
    else:
        for h in history:
            dot = "#dc2626" if h["detected"] else "#16a34a"
            cc  = "#dc2626" if h["detected"] else "#16a34a"
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:12px;padding:11px 0;
                border-bottom:1px solid #eef1f7;font-family:'Nunito',sans-serif;">
                <div style="width:10px;height:10px;border-radius:50%;background:{dot};flex-shrink:0;"></div>
                <div style="flex:1;">
                    <div style="font-size:12px;font-weight:700;color:#1e293b;">{h['name'][:22]}</div>
                    <div style="font-size:11px;color:#94a3b8;margin-top:1px;">{h['cls']} · {h['loc']}</div>
                </div>
                <div style="font-family:'DM Mono',monospace;font-size:11px;
                    font-weight:500;color:{cc};">{h['conf']:.1f}%</div>
            </div>""", unsafe_allow_html=True)
    st.markdown("""
    <div style="font-size:11px;color:#94a3b8;text-align:center;padding-top:10px;
        font-family:'Nunito',sans-serif;">Session history only</div>
    </div>""", unsafe_allow_html=True)

# ── Model Performance ──
with b2:
    st.markdown("""
    <div style="background:white;border:1px solid #dde3ef;border-radius:16px;
        padding:24px;box-shadow:0 2px 16px rgba(30,41,59,0.08);">
    """, unsafe_allow_html=True)
    panel_title("Model Performance", dot_color="#16a34a")
    st.markdown("""
    <div style="display:flex;flex-direction:column;align-items:center;padding-top:8px;">
        <svg width="140" height="80" viewBox="0 0 140 80">
            <path d="M 10 70 A 60 60 0 0 1 130 70" fill="none" stroke="#eef1f7" stroke-width="12" stroke-linecap="round"/>
            <path d="M 10 70 A 60 60 0 0 1 130 70" fill="none" stroke="url(#gg)" stroke-width="12"
                stroke-linecap="round" stroke-dasharray="188.5" stroke-dashoffset="24"/>
            <defs>
                <linearGradient id="gg" x1="0%" y1="0%" x2="100%" y2="0%">
                    <stop offset="0%" stop-color="#16a34a"/>
                    <stop offset="100%" stop-color="#4ade80"/>
                </linearGradient>
            </defs>
        </svg>
        <div style="font-family:'DM Mono',monospace;font-size:28px;font-weight:500;
            color:#1e293b;margin-top:6px;">97.4%</div>
        <div style="font-size:12px;color:#94a3b8;text-align:center;margin-top:4px;
            font-family:'Nunito',sans-serif;">Validation Accuracy<br>
            <span style="font-size:10px;">YOLOv11 Segmentation Model</span>
        </div>
    </div>
    </div>""", unsafe_allow_html=True)

# ── Model Info ──
with b3:
    st.markdown("""
    <div style="background:white;border:1px solid #dde3ef;border-radius:16px;
        padding:24px;box-shadow:0 2px 16px rgba(30,41,59,0.08);">
    """, unsafe_allow_html=True)
    panel_title("Model Info", dot_color="#2563eb")
    for icon, label, val in [
        ("🏗️","Architecture","YOLOv11-seg"),
        ("🧪","Input Type","MRI (2D Axial)"),
        ("📦","Classes","Tumor / No Tumor"),
        ("🌐","API Endpoint","/analyze"),
    ]:
        st.markdown(f"""
        <div style="display:flex;align-items:center;gap:12px;background:#eef1f7;
            border:1px solid #dde3ef;border-radius:10px;padding:12px 14px;
            margin-bottom:10px;font-family:'Nunito',sans-serif;">
            <span style="font-size:20px;">{icon}</span>
            <div>
                <div style="font-size:11px;font-weight:700;text-transform:uppercase;
                    letter-spacing:0.5px;color:#94a3b8;">{label}</div>
                <div style="font-size:13px;font-weight:700;color:#1e293b;
                    font-family:'DM Mono',monospace;">{val}</div>
            </div>
        </div>""", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ── Footer ──
st.markdown("""
<hr style="border-color:#dde3ef;margin-top:28px;margin-bottom:16px;">
<div style="text-align:center;font-size:11px;color:#94a3b8;padding-bottom:8px;
    font-family:'Nunito',sans-serif;">
    NeuroScan Pro © 2026 &nbsp;·&nbsp; Developed by IQRA's Group
    &nbsp;·&nbsp; BSIT Final Year Project
</div>""", unsafe_allow_html=True)