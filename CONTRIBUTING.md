# Contributing

感謝你願意協助改進本專案。

## 開發流程

1. Fork 本專案
2. 建立新的分支

```bash
git checkout -b feature/your-feature-name
```

3. 安裝依賴套件

```bash
pip install -r requirements.txt
```

4. 執行 Streamlit App

```bash
streamlit run app.py
```

5. 完成修改後送出 Pull Request

## 程式風格

請盡量遵守以下原則：

- 函數名稱使用清楚的英文命名
- 程式註釋可以使用中文，方便學習者理解
- 抽樣方法請放在 `samplers/`
- 繪圖與檢定工具請放在 `utils/`
- `app.py` 盡量保持簡潔，只負責 UI 與流程控制

## 新增抽樣方法建議

若要新增新的分布或抽樣方法，建議：

1. 在 `samplers/` 新增一個獨立模組
2. 在 `app.py` 的選單中加入方法
3. 在 README 中補上方法說明與公式
4. 確認圖形與 KS 檢定能正常顯示

## Commit 訊息建議

可以使用簡單格式：

```text
feat: add inverse transform sampling
fix: correct cauchy histogram range
docs: update README formulas
refactor: simplify app entry point
```
