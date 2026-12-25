r"""
This test file contains tests that involve the cumulative distribution
function and associated calculations like the Kolmogorov-Smirnov distance.
"""

import unittest
import powerlaw

import numpy as np
from numpy.testing import assert_allclose


class TestCDF(unittest.TestCase):

    def test_cdf_no_repeated_values_ordered(self):
        x = [1, 2, 3, 4, 10]

        x_sorted, CDF = powerlaw.cdf(x)

        # Check array is sorted
        assert_allclose(x_sorted[-1], np.max(x))

        # CDF gives probability of less than or equal to some value.
        # The last element is the max of the sample. All other elements
        # are therefore smaller than or equal, and the CDF should be 1.
        assert_allclose(CDF[-1], 1.0)

    def test_cdf_no_repeated_values(self):
        x = [1, 4, 3, 10, 2]

        x_sorted, CDF = powerlaw.cdf(x)

        assert_allclose(CDF[-1], 1.0)

    def test_cdf_repeated_values(self):
        x = [1, 4, 1, 2, 3, 2, 10]

        x_sorted, CDF = powerlaw.cdf(x)

        assert_allclose(CDF[-1], 1.0)

    def test_cdf_uniform_data(self):
        x = np.random.uniform(0, 1, size=1000)

        x_sorted, CDF = powerlaw.cdf(x)
        assert_allclose(CDF[-1], 1.0)

    def test_cdf_uniform_data_discrete(self):
        x = np.random.uniform(0, 10, size=1000).astype(np.int64)

        x_sorted, CDF = powerlaw.cdf(x)
        assert_allclose(CDF[-1], 1.0)

    def test_cdf_uniform_data_discrete(self):
        x = np.random.uniform(0, 10, size=1000).astype(np.int64)

        x_sorted, CDF = powerlaw.cdf(x)
        assert_allclose(CDF[-1], 1.0)


class TestKSDistance(unittest.TestCase):

    def test_ksd_scipy(self):
        from scipy.stats import kstest

        N = 100
        alpha = 1.5
        xmin = 1

        dist = powerlaw.Power_Law(alpha=alpha, xmin=xmin)
        data = dist.generate_random(N)
        fit = powerlaw.Fit(data, discrete=False, xmin=xmin)

        scipy_ks = kstest(data, fit.power_law.cdf).statistic
        powerlaw_ks = fit.power_law.KS()

        assert_allclose(scipy_ks, powerlaw_ks)

    def test_ksd_scipy_discrete(self):
        from scipy.stats import kstest

        N = 100
        alpha = 1.5
        xmin = 1

        dist = powerlaw.Power_Law(alpha=alpha, xmin=xmin, discrete=True)
        data = dist.generate_random(N)
        fit = powerlaw.Fit(data, discrete=True, xmin=xmin)

        scipy_ks = kstest(data, fit.power_law.cdf).statistic
        powerlaw_ks = fit.power_law.KS()

        assert_allclose(scipy_ks, powerlaw_ks)

if __name__ == '__main__':
    unittest.main()
