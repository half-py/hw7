# 隨機樣本產生與分布檢定 UI

本專案使用 Python 與 Streamlit 製作一個互動式 UI，用來展示不同方法產生隨機樣本，並比較模擬樣本與理論分布的差異。

目前支援三種抽樣方法：

1. Acceptance-Rejection 方法產生標準常態分布 $N(0,1)$
2. Box-Muller 極座標轉換產生標準常態分布 $N(0,1)$
3. Acceptance-Rejection 方法產生標準柯西分布 $\mathrm{Cauchy}(0,1)$

每一種方法都會提供：

- 隨機樣本產生
- 樣本摘要統計量
- 樣本直方圖與理論密度函數比較
- Kolmogorov-Smirnov 檢定
- 前 20 筆樣本預覽

---

## 專案結構

```text
sampling_ui_project/
│
├── app.py
│
├── samplers/
│   ├── __init__.py
│   ├── normal_ar.py
│   ├── normal_box_muller.py
│   └── cauchy_ar.py
│
├── utils/
│   ├── __init__.py
│   ├── plot_utils.py
│   └── test_utils.py
│
└── requirements.txt
```

---

## 檔案說明

| 檔案 | 功能 |
|---|---|
| `app.py` | Streamlit 程式入口，負責 UI 與流程控制 |
| `samplers/normal_ar.py` | 使用 Acceptance-Rejection 方法產生標準常態分布 |
| `samplers/normal_box_muller.py` | 使用 Box-Muller 極座標轉換產生標準常態分布 |
| `samplers/cauchy_ar.py` | 使用 Acceptance-Rejection 方法產生標準柯西分布 |
| `utils/plot_utils.py` | 畫出樣本直方圖與理論密度函數 |
| `utils/test_utils.py` | 執行 Kolmogorov-Smirnov 檢定 |
| `requirements.txt` | 專案所需套件 |

---

## 安裝方式

請先確認已安裝 Python。

建議 Python 版本：

```bash
Python 3.9+
```

建立虛擬環境：

```bash
python -m venv .venv
```

啟動虛擬環境。

Windows PowerShell：

```bash
.venv\Scripts\Activate.ps1
```

Windows CMD：

```bash
.venv\Scripts\activate
```

macOS / Linux：

```bash
source .venv/bin/activate
```

安裝套件：

```bash
pip install -r requirements.txt
```

---

## requirements.txt

如果尚未建立 `requirements.txt`，可以放入以下內容：

```txt
streamlit
numpy
matplotlib
scipy
```

---

## 執行方式

在專案資料夾中執行：

```bash
streamlit run app.py
```

執行後，瀏覽器會自動開啟 Streamlit UI。

---

## 使用方式

在側邊欄中可以設定：

1. 抽樣方法
2. 樣本數
3. 隨機種子

按下「產生樣本」後，主畫面會顯示：

- 樣本數
- 樣本平均數
- 樣本中位數
- 樣本標準差
- 直方圖與理論密度比較
- KS 檢定結果
- 前 20 筆樣本

---

## 方法一：Acceptance-Rejection 產生標準常態分布

目標分布為標準常態分布：

$$
f(x)=\frac{1}{\sqrt{2\pi}}e^{-x^2/2}
$$

本專案使用 Laplace 分布作為提議分布：

$$
g(x)=\frac{1}{2}e^{-|x|}
$$

Acceptance-Rejection 方法的核心想法是找到一個常數 $M$，使得：

$$
f(x) \leq M g(x)
$$

然後從提議分布 $g(x)$ 抽樣，再用以下機率接受樣本：

$$
\frac{f(x)}{M g(x)}
$$

若接受，該樣本就被視為來自目標分布 $f(x)$。

---

## 方法二：Box-Muller 極座標轉換產生標準常態分布

若：

$$
U_1, U_2 \sim \mathrm{Uniform}(0,1)
$$

令：

$$
R = \sqrt{-2\log U_1}
$$

$$
\theta = 2\pi U_2
$$

則：

$$
Z_1 = R\cos(\theta)
$$

$$
Z_2 = R\sin(\theta)
$$

會服從標準常態分布：

$$
Z_1, Z_2 \sim N(0,1)
$$

因此 Box-Muller 方法可以一次產生兩個標準常態樣本。

---

## 方法三：Acceptance-Rejection 產生標準柯西分布

目標分布為標準柯西分布：

$$
f(x)=\frac{1}{\pi(1+x^2)}
$$

本專案使用以下提議分布：

$$
g(x)=\frac{1}{2(1+|x|)^2}
$$

此提議分布的尾巴夠厚，可以用來包住柯西分布。

Acceptance-Rejection 方法同樣需要找到常數 $M$，使得：

$$
f(x) \leq M g(x)
$$

本專案使用：

$$
M=\frac{4}{\pi}
$$

接受機率為：

$$
\frac{f(x)}{M g(x)}
$$

---

## 為什麼柯西分布的圖要限制範圍？

標準柯西分布具有厚尾特性，因此很容易產生極端值，例如：

$$
1000,\ -3000,\ 5000
$$

如果直接畫完整樣本範圍，x 軸會被極端值拉得很寬，使得主要密度集中區域看起來像一條細線。

因此在畫圖時，本專案使用：

```python
range=(x_min, x_max)
```

讓直方圖只顯示主要區間，例如：

$$
[-10,10]
$$

但要注意，這只是繪圖視覺化上的限制，KS 檢定仍然使用完整樣本。

---

## Kolmogorov-Smirnov 檢定

本專案使用 Kolmogorov-Smirnov 檢定比較模擬樣本與理論分布。

虛無假設：

$$
H_0: \text{樣本來自指定理論分布}
$$

對立假設：

$$
H_1: \text{樣本不是來自指定理論分布}
$$

若：

$$
p\text{-value} > 0.05
$$

通常表示沒有足夠證據拒絕 $H_0$，也就是樣本看起來沒有明顯偏離目標分布。

若：

$$
p\text{-value} \leq 0.05
$$

則表示拒絕 $H_0$，樣本可能與理論分布存在明顯差異。

---

## 中文字體顯示問題

若圖中的中文無法正常顯示，可以在 `utils/plot_utils.py` 中設定 Matplotlib 字體：

```python
plt.rcParams["font.sans-serif"] = [
    "Microsoft JhengHei",
    "SimHei",
    "Noto Sans CJK TC",
    "Arial Unicode MS"
]

plt.rcParams["axes.unicode_minus"] = False
```

其中：

- `Microsoft JhengHei`：Windows 常見的微軟正黑體
- `SimHei`：黑體
- `Noto Sans CJK TC`：Noto 繁體中文字體
- `Arial Unicode MS`：支援多語系的字體

---

## 技術重點

本專案涵蓋以下統計與程式概念：

- 隨機變數模擬
- 均勻分布抽樣
- Acceptance-Rejection 方法
- Box-Muller 轉換
- 標準常態分布
- 標準柯西分布
- 機率密度函數
- 直方圖與理論密度比較
- Kolmogorov-Smirnov 檢定
- Streamlit UI 設計
- Python 模組化設計

---

## 未來可擴充方向

未來可以加入更多抽樣方法，例如：

- 反函數法產生指數分布
- 反函數法產生標準柯西分布
- Gamma 分布抽樣
- Poisson 分布抽樣
- Metropolis-Hastings 方法
- Gibbs Sampling
- 多變量常態分布抽樣

也可以進一步加入：

- 樣本平均收斂動畫
- 不同樣本數下的分布比較
- 多次模擬下的 p-value 分布
- Q-Q plot
- CDF 比較圖
- 匯出樣本 CSV 功能

---

## 作者

本專案用於統計模擬、隨機抽樣方法與分布檢定的學習展示。
