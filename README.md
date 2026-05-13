# Random Sampling Simulation UI

<p align="center">
  <img src="assets/app_overview.png" alt="Application Overview" width="850">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/UI-Streamlit-ff4b4b?logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/Charts-Matplotlib-orange" alt="Matplotlib">
  <img src="https://img.shields.io/badge/Stats-SciPy-8CAAE6?logo=scipy&logoColor=white" alt="SciPy">
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey" alt="Platform">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="License">
</p>

<p align="center">
  <b>An interactive Streamlit application for random sampling simulation, distribution comparison, and goodness-of-fit testing.</b>
</p>

---

## Overview

This project provides a simple but structured statistical simulation interface built with **Python** and **Streamlit**.  
It demonstrates how to generate random samples from target distributions, visualise the simulated samples against theoretical density functions, and evaluate the sampling result using the Kolmogorov-Smirnov goodness-of-fit test.

目前支援三種抽樣方法：

1. Acceptance-Rejection Sampling for the standard normal distribution $N(0,1)$
2. Box-Muller Transform for the standard normal distribution $N(0,1)$
3. Acceptance-Rejection Sampling for the standard Cauchy distribution $\mathrm{Cauchy}(0,1)$

---

## Demo

> Put your result screenshot here:
>
> ```text
> assets/app_overview.png
> ```
>
> 建議只放一張完整 UI 成果圖即可，讓 GitHub 首頁保持乾淨。

<p align="center">
  <img src="assets/app_overview.png" alt="Sampling Simulation UI Demo" width="850">
</p>

---

## Features

| Feature | Description |
|---|---|
| Interactive UI | Use Streamlit to control sampling method, sample size, and random seed |
| Random Sampling | Generate samples using Acceptance-Rejection and Box-Muller methods |
| Distribution Comparison | Compare simulated histogram with the theoretical density curve |
| Goodness-of-Fit Test | Apply the Kolmogorov-Smirnov test |
| Modular Design | Separate samplers, plotting utilities, and statistical tests |
| Chinese Plot Support | Support Chinese labels in Matplotlib figures |

---

## Project Structure

```text
sampling_ui_project/
│
├── app.py
├── README.md
├── requirements.txt
│
├── assets/
│   └── app_overview.png
│
├── samplers/
│   ├── __init__.py
│   ├── normal_ar.py
│   ├── normal_box_muller.py
│   └── cauchy_ar.py
│
└── utils/
    ├── __init__.py
    ├── plot_utils.py
    └── test_utils.py
```

---

## Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd sampling_ui_project
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

Windows CMD:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

After launching the app, use the sidebar to choose:

- Sampling method
- Sample size $n$
- Random seed

The application will display:

- Sample size
- Sample mean
- Sample median
- Sample standard deviation
- Histogram with theoretical density curve
- KS statistic
- p-value
- First 20 generated samples

---

## Statistical Methods

### 1. Acceptance-Rejection Sampling for $N(0,1)$

The target density is the standard normal density:

$$
f(x)=\frac{1}{\sqrt{2\pi}}e^{-x^2/2}.
$$

The proposal distribution used in this project is the Laplace distribution:

$$
g(x)=\frac{1}{2}e^{-|x|}.
$$

Acceptance-Rejection Sampling requires a constant $M$ such that:

$$
f(x) \leq M g(x), \qquad \forall x.
$$

A proposed sample $X$ is accepted with probability:

$$
\alpha(X)=\frac{f(X)}{M g(X)}.
$$

---

### 2. Box-Muller Transform for $N(0,1)$

Let:

$$
U_1, U_2 \sim \mathrm{Uniform}(0,1).
$$

Define:

$$
R = \sqrt{-2\log U_1},
$$

$$
\theta = 2\pi U_2.
$$

Then:

$$
Z_1 = R\cos(\theta),
$$

$$
Z_2 = R\sin(\theta),
$$

and:

$$
Z_1, Z_2 \sim N(0,1).
$$

Therefore, the Box-Muller method generates two independent standard normal samples at once.

---

### 3. Acceptance-Rejection Sampling for $\mathrm{Cauchy}(0,1)$

The target density is the standard Cauchy density:

$$
f(x)=\frac{1}{\pi(1+x^2)}.
$$

The proposal density used in this project is:

$$
g(x)=\frac{1}{2(1+|x|)^2}.
$$

This proposal distribution has sufficiently heavy tails to dominate the Cauchy density.  
The constant used in this project is:

$$
M=\frac{4}{\pi}.
$$

The acceptance probability is:

$$
\alpha(X)=\frac{f(X)}{M g(X)}.
$$

---

## Why the Cauchy Plot Uses a Limited Range

The standard Cauchy distribution has heavy tails, so it may generate extreme values such as:

$$
1000,\quad -3000,\quad 5000.
$$

If the histogram is drawn over the full sample range, the x-axis may become extremely wide and the main density region will be visually compressed.

Therefore, the histogram range is limited for visualisation:

```python
range=(x_min, x_max)
```

For the standard Cauchy case, the default display range is:

$$
[-10,10].
$$

This only affects the plot.  
The KS test still uses the complete sample without removing extreme values.

---

## Kolmogorov-Smirnov Test

The Kolmogorov-Smirnov test compares the empirical distribution function of the generated samples with the theoretical cumulative distribution function.

Null hypothesis:

$$
H_0: \text{the samples are drawn from the specified theoretical distribution}.
$$

Alternative hypothesis:

$$
H_1: \text{the samples are not drawn from the specified theoretical distribution}.
$$

If:

$$
p\text{-value} > 0.05,
$$

there is not enough evidence to reject $H_0$.

If:

$$
p\text{-value} \leq 0.05,
$$

the sample may significantly deviate from the target distribution.

---

## Code Design

The application is designed to keep `app.py` simple.

| Module | Responsibility |
|---|---|
| `app.py` | Streamlit UI and workflow control |
| `samplers/normal_ar.py` | Acceptance-Rejection Sampling for $N(0,1)$ |
| `samplers/normal_box_muller.py` | Box-Muller Transform |
| `samplers/cauchy_ar.py` | Acceptance-Rejection Sampling for $\mathrm{Cauchy}(0,1)$ |
| `utils/plot_utils.py` | Histogram and theoretical density plotting |
| `utils/test_utils.py` | Kolmogorov-Smirnov test |

---

## Chinese Font Support

If Chinese characters cannot be displayed correctly in Matplotlib figures, set the font configuration in `utils/plot_utils.py`:

```python
plt.rcParams["font.sans-serif"] = [
    "Microsoft JhengHei",
    "SimHei",
    "Noto Sans CJK TC",
    "Arial Unicode MS"
]

plt.rcParams["axes.unicode_minus"] = False
```

---

## Requirements

```txt
streamlit
numpy
matplotlib
scipy
```

---

## Future Work

Possible extensions include:

- Inverse Transform Sampling
- Exponential distribution sampling
- Gamma distribution sampling
- Poisson distribution sampling
- Q-Q plot
- CDF comparison plot
- repeated p-value simulation
- CSV export
- PNG export

---

## License

This project is released under the MIT License.
