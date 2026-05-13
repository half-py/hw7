import numpy as np
from scipy.stats import norm


def generate_normal_ar(n):
    """
    使用 Acceptance-Rejection 方法產生標準常態分布 N(0,1)

    目標分布：
        f(x) = 標準常態密度

    提議分布：
        g(x) = Laplace(0,1)

    接受條件：
        U <= f(x) / (M g(x))
    """

    samples = []

    # 對 N(0,1) 與 Laplace(0,1)，可取此 M
    M = np.sqrt(2 / np.pi) * np.exp(1 / 2)

    while len(samples) < n:
        # 從 Laplace(0,1) 抽樣
        x = np.random.laplace(loc=0, scale=1)

        # 從 U(0,1) 抽一個數，用來決定是否接受
        u = np.random.uniform(0, 1)

        # 目標分布密度 f(x)
        f_x = norm.pdf(x)

        # 提議分布密度 g(x)
        g_x = 0.5 * np.exp(-abs(x))

        # Acceptance-Rejection 接受條件
        if u <= f_x / (M * g_x):
            samples.append(x)

    return np.array(samples)