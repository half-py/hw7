import streamlit as st
import numpy as np

from scipy.stats import norm, cauchy

from samplers.normal_ar import generate_normal_ar
from samplers.normal_box_muller import generate_normal_box_muller
from samplers.cauchy_ar import generate_cauchy_ar

from utils.plot_utils import plot_compare
from utils.test_utils import ks_test


st.set_page_config(
    page_title="隨機樣本產生器",
    layout="wide"
)


def main():
    st.title("隨機樣本產生與分布檢定 UI")

    st.markdown("""
    本程式包含三種抽樣方法：

    1. Acceptance-Rejection 方法產生標準常態分布  
    2. Box-Muller 極座標轉換產生標準常態分布  
    3. Acceptance-Rejection 方法產生標準柯西分布  
    """)

    st.sidebar.header("參數設定")

    method = st.sidebar.selectbox(
        "選擇抽樣方法",
        [
            "Acceptance-Rejection：標準常態分布",
            "Box-Muller：標準常態分布",
            "Acceptance-Rejection：標準柯西分布"
        ]
    )

    n = st.sidebar.slider(
        "樣本數 n",
        min_value=100,
        max_value=50000,
        value=10000,
        step=100
    )

    seed = st.sidebar.number_input(
        "隨機種子 seed",
        min_value=0,
        value=42,
        step=1
    )

    if st.sidebar.button("產生樣本"):
        np.random.seed(seed)

        if method == "Acceptance-Rejection：標準常態分布":
            samples = generate_normal_ar(n)
            pdf_func = norm.pdf
            dist_name = "norm"
            x_min, x_max = -5, 5
            title = "Acceptance-Rejection 產生標準常態分布 N(0,1)"

        elif method == "Box-Muller：標準常態分布":
            samples = generate_normal_box_muller(n)
            pdf_func = norm.pdf
            dist_name = "norm"
            x_min, x_max = -5, 5
            title = "Box-Muller 極座標轉換產生標準常態分布 N(0,1)"

        else:
            samples = generate_cauchy_ar(n)
            pdf_func = cauchy.pdf
            dist_name = "cauchy"
            x_min, x_max = -10, 10
            title = "Acceptance-Rejection 產生標準柯西分布 Cauchy(0,1)"

        st.subheader("一、樣本摘要")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("樣本數", len(samples))
        col2.metric("樣本平均數", f"{np.mean(samples):.4f}")
        col3.metric("樣本中位數", f"{np.median(samples):.4f}")
        col4.metric("樣本標準差", f"{np.std(samples):.4f}")

        st.subheader("二、樣本直方圖與理論密度比較")

        fig = plot_compare(
            samples=samples,
            pdf_func=pdf_func,
            x_min=x_min,
            x_max=x_max,
            title=title
        )

        st.pyplot(fig)

        st.subheader("三、Kolmogorov-Smirnov 檢定")

        test_result = ks_test(samples, dist_name)

        st.write(f"KS statistic：`{test_result['statistic']:.6f}`")
        st.write(f"p-value：`{test_result['pvalue']:.6f}`")

        if test_result["pvalue"] > 0.05:
            st.success("結果：p-value > 0.05，沒有足夠證據拒絕 H₀，樣本看起來符合目標分布。")
        else:
            st.warning("結果：p-value ≤ 0.05，拒絕 H₀，樣本可能與目標分布存在明顯差異。")

        with st.expander("查看前 20 筆樣本"):
            st.write(samples[:20])


if __name__ == "__main__":
    main()