from scipy.stats import kstest


def ks_test(samples, dist_name):
    """
    Kolmogorov-Smirnov 檢定

    H0：樣本來自指定理論分布
    H1：樣本不是來自指定理論分布

    dist_name 可以是：
        "norm"
        "cauchy"
    """

    result = kstest(samples, dist_name)

    return {
        "statistic": result.statistic,
        "pvalue": result.pvalue
    }