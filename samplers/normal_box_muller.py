import numpy as np


def generate_normal_box_muller(n):
    """
    使用 Box-Muller 極座標轉換產生標準常態分布 N(0,1)

    若 U1, U2 ~ Uniform(0,1)，則：

        R = sqrt(-2 log U1)
        theta = 2 pi U2

    則：

        Z1 = R cos(theta)
        Z2 = R sin(theta)

    皆服從 N(0,1)。
    """

    samples = []

    while len(samples) < n:
        # 產生兩個 U(0,1)
        u1 = np.random.uniform(0, 1)
        u2 = np.random.uniform(0, 1)

        # 極座標轉換
        r = np.sqrt(-2 * np.log(u1))
        theta = 2 * np.pi * u2

        z1 = r * np.cos(theta)
        z2 = r * np.sin(theta)

        samples.append(z1)

        # 避免超過指定樣本數
        if len(samples) < n:
            samples.append(z2)

    return np.array(samples)