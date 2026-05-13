import numpy as np
import matplotlib.pyplot as plt


# 設定中文字體
plt.rcParams["font.sans-serif"] = [
    "Microsoft JhengHei",
    "SimHei",
    "Noto Sans CJK TC",
    "Arial Unicode MS"
]

# 正常顯示負號
plt.rcParams["axes.unicode_minus"] = False


def plot_compare(samples, pdf_func, x_min, x_max, title):
    """
    畫樣本直方圖，並疊上理論密度函數

    注意：
    柯西分布尾巴很厚，可能抽到極端值。
    因此 plt.hist() 裡面要加 range=(x_min, x_max)，
    否則圖片會被極端值拉歪。
    """

    x = np.linspace(x_min, x_max, 500)

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.hist(
        samples,
        bins=60,
        range=(x_min, x_max),
        density=True,
        alpha=0.6,
        label="模擬樣本直方圖"
    )

    ax.plot(
        x,
        pdf_func(x),
        linewidth=2,
        label="理論密度"
    )

    ax.set_title(title)
    ax.set_xlabel("x")
    ax.set_ylabel("Density")
    ax.legend()
    ax.grid(alpha=0.3)

    return fig