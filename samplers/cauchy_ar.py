import numpy as np
from scipy.stats import cauchy


def generate_cauchy_ar(n):
    """
    使用 Acceptance-Rejection 方法產生標準柯西分布 Cauchy(0,1)

    目標分布：
        f(x) = 1 / [pi(1+x^2)]

    提議分布：
        g(x) = 1 / [2(1+|x|)^2]

    此提議分布的尾巴夠厚，可以包住柯西分布。
    """

    samples = []

    # 使 f(x) <= M g(x) 的常數
    M = 4 / np.pi

    while len(samples) < n:
        # 產生 Y >= 0，密度為 1 / (1+y)^2
        u = np.random.uniform(0, 1)
        y = u / (1 - u)

        # 隨機給正負號，使分布左右對稱
        sign = np.random.choice([-1, 1])
        x = sign * y

        # 再抽一個 U(0,1) 決定是否接受
        u_accept = np.random.uniform(0, 1)

        # 目標密度 f(x)
        f_x = cauchy.pdf(x)

        # 提議密度 g(x)
        g_x = 1 / (2 * (1 + abs(x)) ** 2)

        # 接受機率
        accept_prob = f_x / (M * g_x)

        if u_accept <= accept_prob:
            samples.append(x)

    return np.array(samples)