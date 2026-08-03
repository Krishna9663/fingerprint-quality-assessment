# 🖐 Fingerprint Quality Assessment & Scoring Pipeline

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red.svg)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-orange.svg)
![Status](https://img.shields.io/badge/Project-Completed-success.svg)

---

# 👨‍💻 Author

**Kamala Lali**

NxtWave Assignment Project

Fingerprint Quality Assessment & Scoring Pipeline

---

## 📌 Project Overview

The **Fingerprint Quality Assessment & Scoring Pipeline** is a Computer Vision-based application that evaluates the quality of contactless fingerprint images captured using a smartphone camera.

The system analyzes multiple quality parameters before biometric processing begins and determines whether the fingerprint image is suitable for authentication.

A user-friendly **Streamlit Dashboard** provides detailed quality metrics, interactive visualizations, and a final **PASS/FAIL** decision along with an overall quality score.

---

## 🎯 Objectives

- Detect blurry fingerprint images.
- Measure image brightness.
- Detect glare caused by overexposure.
- Verify Region of Interest (ROI) completeness.
- Evaluate fingerprint ridge clarity.
- Generate a composite quality score (0–100).
- Recommend whether the image is suitable for biometric processing.

---

## ✨ Features

- 📤 Upload fingerprint images
- 🔍 Automatic fingerprint quality assessment
- ⭐ Composite Quality Score (0–100)
- ✅ PASS / ❌ FAIL decision
- 📊 Interactive Plotly charts
- 📈 Progress indicators
- 📋 Detailed quality report
- 📄 Downloadable analysis report
- 🎨 Professional Streamlit dashboard

---

# 🛠 Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core Programming Language |
| OpenCV | Image Processing |
| NumPy | Numerical Computation |
| Pandas | Data Analysis |
| Plotly | Interactive Charts |
| Streamlit | Web Dashboard |
| Pillow | Image Handling |

---

# 📂 Project Structure

```
FingerprintQualityAssessment/
│
├── quality_app.py             # Streamlit Dashboard
├── quality_assessment.py      # Image Quality Functions
├── requirements.txt
├── README.md
│
├── images/
│   ├── good/
│   ├── blurry/
│   ├── glare/
│   ├── dark/
│   └── roi/
│
└── outputs/
```

---

# ⚙️ Installation

## 1 Clone the Repository

```bash
git clone https://github.com/krishna9663/fingerprint-quality-assessment.git

cd fingerprint-quality-assessment
```

---

## 2 Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3 Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4 Run the Application

```bash
streamlit run quality_app.py
```

The application will open automatically in your browser.

Default URL

```
http://localhost:8501
```

---

# 📊 Quality Metrics

The application evaluates five independent quality metrics.

## 1️⃣ Blur Detection

**Method Used**

- Laplacian Variance

**Purpose**

Detects whether the fingerprint image is blurry.

---

## 2️⃣ Brightness Detection

**Method Used**

- Mean Pixel Intensity

**Purpose**

Checks whether the fingerprint image is too dark or too bright.

---

## 3️⃣ Glare Detection

**Method Used**

- Bright Pixel Percentage

**Purpose**

Detects overexposed regions caused by reflections or flashlight glare.

---

## 4️⃣ ROI Completeness

**Method Used**

- Binary Thresholding

**Purpose**

Measures whether sufficient fingerprint area is visible.

---

## 5️⃣ Ridge Clarity

**Method Used**

- Edge-Based Analysis

**Purpose**

Evaluates whether fingerprint ridges are clear enough for biometric matching.

---

# ⭐ Composite Quality Score

The final quality score is calculated by combining all five quality metrics.

```
Quality Score =

Blur +
Brightness +
Glare +
ROI +
Ridge Clarity
```

The final score ranges from

```
0 – 100
```

Decision Rule

| Score | Result |
|--------|---------|
| ≥ 80 | PASS |
| < 80 | FAIL |

---

# 📊 Dashboard

The Streamlit dashboard provides

- Uploaded fingerprint preview
- Overall quality score
- PASS / FAIL status
- Individual quality metrics
- Interactive charts
- Download report option

---

# 📄 Output Report

The generated report includes

- Blur Score
- Brightness
- Glare Fraction
- ROI Fraction
- Ridge Score
- Composite Score
- Final Decision

---

# 🚀 Future Improvements

- Gabor Filter-based ridge enhancement
- NFIQ2 quality estimation
- AI-based fingerprint segmentation
- Deep Learning quality assessment
- PDF report generation
- Cloud deployment
- Mobile application integration

---

# 📸 Sample Workflow

```
Upload Fingerprint

        │

        ▼

Preprocessing

        │

        ▼

Blur Detection

        │

        ▼

Brightness Check

        │

        ▼

Glare Detection

        │

        ▼

ROI Detection

        │

        ▼

Ridge Clarity

        │

        ▼

Quality Score

        │

        ▼

PASS / FAIL
```

---

# 🎓 Learning Outcomes

This project demonstrates knowledge of

- Computer Vision
- Image Processing
- Python Programming
- OpenCV
- Streamlit
- Data Visualization
- Quality Assessment
- Interactive Dashboard Development

---


# 📜 License

This project is developed for educational purposes as part of the **NxtWave Assignment**.

---

## ⭐ Thank You

Thank you for exploring this project.

If you found this project useful, consider giving it a ⭐ on GitHub.
