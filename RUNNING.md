# 執行教學

## 1. 下載專案

可以使用 Git clone：

```bash
git clone <your-repository-url>
cd sampling_ui_project
```

或直接下載 ZIP 後解壓縮。

## 2. 建立虛擬環境

```bash
python -m venv .venv
```

## 3. 啟動虛擬環境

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

## 4. 安裝套件

```bash
pip install -r requirements.txt
```

## 5. 啟動 Streamlit

```bash
streamlit run app.py
```

## 6. 常見問題

### 中文無法顯示

請確認 `utils/plot_utils.py` 中有設定：

```python
plt.rcParams["font.sans-serif"] = [
    "Microsoft JhengHei",
    "SimHei",
    "Noto Sans CJK TC",
    "Arial Unicode MS"
]
plt.rcParams["axes.unicode_minus"] = False
```

### PowerShell 無法啟動虛擬環境

若出現執行原則限制，可以改用 CMD 啟動：

```bash
.venv\Scripts\activate
```

或在 PowerShell 中執行：

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### 柯西分布圖形看起來很怪

柯西分布有厚尾，會出現很大的極端值。畫圖時應限制直方圖顯示範圍，例如：

```python
range=(x_min, x_max)
```

KS 檢定仍然應使用完整樣本，不要刪除極端值。
