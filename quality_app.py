import streamlit as st
from PIL import Image
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from quality_assessment import calculate_quality_score

# --------------------------------------------------
# Page Config
# --------------------------------------------------
st.set_page_config(
    page_title="Fingerprint Quality Assessment",
    page_icon="🖐",
    layout="wide"
)

# --------------------------------------------------
# CSS
# --------------------------------------------------
st.markdown("""
<style>

.header{
    background:linear-gradient(90deg,#2563EB,#1D4ED8);
    color:white;
    padding:20px;
    border-radius:15px;
    text-align:center;
    margin-bottom:20px;
}

.result-pass{
    background:#D1FAE5;
    color:#065F46;
    padding:15px;
    border-radius:10px;
    text-align:center;
    font-size:22px;
    font-weight:bold;
}

.result-fail{
    background:#FECACA;
    color:#991B1B;
    padding:15px;
    border-radius:10px;
    text-align:center;
    font-size:22px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Header
# --------------------------------------------------
st.markdown("""
<div class="header">
<h1>🖐 Fingerprint Quality Assessment Dashboard</h1>
<p>AI Powered Fingerprint Image Quality Evaluation</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Upload Image
# --------------------------------------------------
uploaded_file = st.file_uploader(
    "📤 Upload Fingerprint Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    temp_path = "temp_image.jpg"
    image.save(temp_path)

    left, right = st.columns(2)

    with left:
        st.subheader("Uploaded Fingerprint")
        st.image(image, use_container_width=True)

    with right:

        st.subheader("Ready for Analysis")

        st.info(
            "Click the button below to evaluate fingerprint quality."
        )

        analyze = st.button(
            "🔍 Analyze Fingerprint",
            use_container_width=True
        )

        if analyze:

            result = calculate_quality_score(temp_path)

            st.markdown("---")

            st.header("📊 Fingerprint Analysis Report")

            # -----------------------------------
            # Score Section
            # -----------------------------------

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "⭐ Quality Score",
                    f"{result['quality_score']}/100"
                )

                st.progress(
                    result["quality_score"] / 100
                )

            with col2:

                if result["status"] == "PASS":

                    st.markdown("""
                    <div class="result-pass">
                    ✅ PASS
                    </div>
                    """, unsafe_allow_html=True)

                    st.balloons()

                else:

                    st.markdown("""
                    <div class="result-fail">
                    ❌ FAIL
                    </div>
                    """, unsafe_allow_html=True)

                    st.warning(
                        "Please upload a better fingerprint image."
                    )

            st.markdown("---")

            # -----------------------------------
            # Quality Checks
            # -----------------------------------

            st.subheader("🧪 Individual Quality Checks")

            c1, c2 = st.columns(2)

            with c1:

                st.markdown("### Blur Detection")

                if not result["blur"]["is_blurry"]:
                    st.success(
                        f"✅ PASS\n\nBlur Score: {result['blur']['blur_score']}"
                    )
                else:
                    st.error(
                        f"❌ FAIL\n\nBlur Score: {result['blur']['blur_score']}"
                    )

                st.markdown("### Brightness Detection")

                if (
                    not result["brightness"]["too_dark"]
                    and
                    not result["brightness"]["too_bright"]
                ):
                    st.success(
                        f"✅ PASS\n\nBrightness: {result['brightness']['brightness']}"
                    )
                else:
                    st.error(
                        f"❌ FAIL\n\nBrightness: {result['brightness']['brightness']}"
                    )

                st.markdown("### Glare Detection")

                if not result["glare"]["has_glare"]:
                    st.success(
                        f"✅ PASS\n\nGlare Fraction: {result['glare']['glare_fraction']}"
                    )
                else:
                    st.error(
                        f"❌ FAIL\n\nGlare Fraction: {result['glare']['glare_fraction']}"
                    )

            with c2:

                st.markdown("### ROI Detection")

                if result["roi"]["roi_complete"]:
                    st.success(
                        f"✅ PASS\n\nROI Fraction: {result['roi']['roi_fraction']}"
                    )
                else:
                    st.error(
                        f"❌ FAIL\n\nROI Fraction: {result['roi']['roi_fraction']}"
                    )

                st.markdown("### Ridge Clarity")

                if result["ridge"]["ridge_clear"]:
                    st.success(
                        f"✅ PASS\n\nRidge Score: {result['ridge']['ridge_score']}"
                    )
                else:
                    st.error(
                        f"❌ FAIL\n\nRidge Score: {result['ridge']['ridge_score']}"
                    )

            st.markdown("---")

            # -----------------------------------
            # Bar Chart
            # -----------------------------------

            chart_df = pd.DataFrame({
                "Metric": [
                    "Blur",
                    "Brightness",
                    "Glare",
                    "ROI",
                    "Ridge"
                ],
                "Value": [
                    result["blur"]["blur_score"],
                    result["brightness"]["brightness"],
                    result["glare"]["glare_fraction"] * 100,
                    result["roi"]["roi_fraction"] * 100,
                    result["ridge"]["ridge_score"]
                ]
            })

            fig = px.bar(
                chart_df,
                x="Metric",
                y="Value",
                text="Value",
                title="Fingerprint Quality Metrics"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            # -----------------------------------
            # Table
            # -----------------------------------

            st.subheader("📋 Detailed Report")

            table = pd.DataFrame({

                "Quality Check": [
                    "Blur",
                    "Brightness",
                    "Glare",
                    "ROI",
                    "Ridge"
                ],

                "Status": [

                    "Pass" if not result["blur"]["is_blurry"] else "Fail",

                    "Pass"
                    if (
                        not result["brightness"]["too_dark"]
                        and
                        not result["brightness"]["too_bright"]
                    )
                    else "Fail",

                    "Pass"
                    if not result["glare"]["has_glare"]
                    else "Fail",

                    "Pass"
                    if result["roi"]["roi_complete"]
                    else "Fail",

                    "Pass"
                    if result["ridge"]["ridge_clear"]
                    else "Fail"
                ]
            })

            st.dataframe(
                table,
                use_container_width=True
            )

            # -----------------------------------
            # Donut Chart
            # -----------------------------------

            passed = result["quality_score"]
            failed = 100 - passed

            fig2 = go.Figure(
                data=[
                    go.Pie(
                        labels=["Quality", "Remaining"],
                        values=[passed, failed],
                        hole=0.6
                    )
                ]
            )

            fig2.update_layout(
                title="Overall Quality Score"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

            # -----------------------------------
            # Download Report
            # -----------------------------------

            report = f"""
FINGERPRINT QUALITY REPORT

-------------------------------------

Blur Score      : {result['blur']['blur_score']}
Brightness      : {result['brightness']['brightness']}
Glare Fraction  : {result['glare']['glare_fraction']}
ROI Fraction    : {result['roi']['roi_fraction']}
Ridge Score     : {result['ridge']['ridge_score']}

-------------------------------------

Overall Score   : {result['quality_score']}/100
Final Status    : {result['status']}

-------------------------------------
"""

            st.download_button(
                label="📄 Download Report",
                data=report,
                file_name="Fingerprint_Report.txt",
                mime="text/plain"
            )

# --------------------------------------------------
# Footer
# --------------------------------------------------

st.markdown("---")

st.markdown(
"""
<center>

### 🖐 Fingerprint Quality Assessment System

Developed using

🐍 Python | 📸 OpenCV | 📊 Plotly | 🌐 Streamlit

</center>
""",
unsafe_allow_html=True
)

