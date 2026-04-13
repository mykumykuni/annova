"""One-way ANOVA for Methods A, B, and C.

This script runs with standard Python only.
If SciPy is installed, it also verifies the result with scipy.stats.f_oneway.
"""

from __future__ import annotations

import math


def mean(values: list[float]) -> float:
    return sum(values) / len(values)


def f_pvalue_right_tail(f_value: float, dfn: int, dfd: int) -> float:
    """Compute right-tail p-value of F distribution.

    For X ~ F(dfn, dfd):
    CDF(x) = I_{ dfn*x / (dfn*x + dfd) }(dfn/2, dfd/2)
    """

    def betacf(a: float, b: float, x: float) -> float:
        max_iter = 500
        eps = 3e-16
        fpmin = 1e-300

        qab = a + b
        qap = a + 1.0
        qam = a - 1.0

        c = 1.0
        d = 1.0 - qab * x / qap
        if abs(d) < fpmin:
            d = fpmin
        d = 1.0 / d
        h = d

        for m in range(1, max_iter + 1):
            m2 = 2 * m

            aa = m * (b - m) * x / ((qam + m2) * (a + m2))
            d = 1.0 + aa * d
            if abs(d) < fpmin:
                d = fpmin
            c = 1.0 + aa / c
            if abs(c) < fpmin:
                c = fpmin
            d = 1.0 / d
            h *= d * c

            aa = -((a + m) * (qab + m) * x) / ((a + m2) * (qap + m2))
            d = 1.0 + aa * d
            if abs(d) < fpmin:
                d = fpmin
            c = 1.0 + aa / c
            if abs(c) < fpmin:
                c = fpmin
            d = 1.0 / d
            delta = d * c
            h *= delta

            if abs(delta - 1.0) < eps:
                break

        return h

    def betai(a: float, b: float, x: float) -> float:
        if x < 0.0 or x > 1.0:
            raise ValueError("x must be in [0, 1]")

        if x == 0.0 or x == 1.0:
            bt = 0.0
        else:
            bt = math.exp(
                math.lgamma(a + b)
                - math.lgamma(a)
                - math.lgamma(b)
                + a * math.log(x)
                + b * math.log(1.0 - x)
            )

        if x < (a + 1.0) / (a + b + 2.0):
            return bt * betacf(a, b, x) / a
        return 1.0 - bt * betacf(b, a, 1.0 - x) / b

    if f_value <= 0:
        return 1.0

    a = dfn / 2.0
    b = dfd / 2.0
    x = (dfn * f_value) / (dfn * f_value + dfd)

    # For very large x near 1, compute the complement branch directly
    # to avoid 1 - CDF catastrophic cancellation.
    if x > (a + 1.0) / (a + b + 2.0):
        bt = math.exp(
            math.lgamma(a + b)
            - math.lgamma(a)
            - math.lgamma(b)
            + a * math.log(x)
            + b * math.log(1.0 - x)
        )
        return bt * betacf(b, a, 1.0 - x) / b

    return 1.0 - betai(a, b, x)


def one_way_anova(*groups: list[float]) -> tuple[float, float, float, float, int, int, float, float]:
    """Return (F, p, ss_between, ss_within, df_between, df_within, ms_between, ms_within)."""
    k = len(groups)
    n_total = sum(len(g) for g in groups)

    group_means = [mean(g) for g in groups]
    grand_mean = sum(sum(g) for g in groups) / n_total

    ss_between = sum(len(g) * (m - grand_mean) ** 2 for g, m in zip(groups, group_means))
    ss_within = sum(sum((x - m) ** 2 for x in g) for g, m in zip(groups, group_means))

    df_between = k - 1
    df_within = n_total - k

    ms_between = ss_between / df_between
    ms_within = ss_within / df_within
    f_value = ms_between / ms_within

    p_value = f_pvalue_right_tail(f_value, df_between, df_within)

    return f_value, p_value, ss_between, ss_within, df_between, df_within, ms_between, ms_within


def main() -> None:
    method_a = [85, 88, 90, 87, 86, 89, 91, 84, 88, 90, 87, 86, 89, 92, 85, 88, 90, 87, 86, 89]
    method_b = [78, 82, 80, 79, 81, 77, 83, 76, 82, 80, 79, 81, 78, 84, 77, 82, 80, 79, 81, 78]
    method_c = [92, 94, 96, 95, 93, 97, 98, 91, 94, 96, 95, 93, 97, 99, 92, 94, 96, 95, 93, 97]

    f_value, p_value, ssb, ssw, dfb, dfw, msb, msw = one_way_anova(method_a, method_b, method_c)

    print("=== One-Way ANOVA (Methods A, B, C) ===")
    print(f"Mean A: {mean(method_a):.2f}")
    print(f"Mean B: {mean(method_b):.2f}")
    print(f"Mean C: {mean(method_c):.2f}")
    print()
    print(f"SS Between: {ssb:.6f}")
    print(f"SS Within : {ssw:.6f}")
    print(f"df Between: {dfb}")
    print(f"df Within : {dfw}")
    print(f"MS Between: {msb:.6f}")
    print(f"MS Within : {msw:.6f}")
    print(f"F-value   : {f_value:.6f}")
    print(f"p-value   : {p_value:.3e}")

    alpha = 0.05
    if p_value < alpha:
        print("Decision  : Reject H0 (at least one mean is different).")
    else:
        print("Decision  : Fail to reject H0 (no significant mean difference).")

    try:
        from scipy.stats import f_oneway  # type: ignore

        scipy_f, scipy_p = f_oneway(method_a, method_b, method_c)
        print()
        print("SciPy check:")
        print(f"F-value   : {scipy_f:.6f}")
        print(f"p-value   : {scipy_p:.3e}")
    except Exception:
        pass


if __name__ == "__main__":
    main()
