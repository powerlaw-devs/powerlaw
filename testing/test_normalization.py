"""
This test file checks that the distributions are normalized between ``xmin``
and ``xmax``.
"""

import unittest

import powerlaw

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad


class TestNormalization(unittest.TestCase):

    def test_pdf_with_xmax(self):
        """
        The pdf should integrate (or sum) to 1 between xmin and xmax.
        """
        xmin, xmax = 1, 50

        distribution_arr = [powerlaw.Power_Law,
                            powerlaw.Exponential,
                            powerlaw.Stretched_Exponential,
                            powerlaw.Truncated_Power_Law,
                            powerlaw.Lognormal,
                            powerlaw.Lognormal]

        # The second lognormal has its peak above xmax
        parameter_arr = [[2.], [0.02], [0.1, 0.5], [1.5, 0.01], [1., 1.], [60., 5.]]

        for distribution, parameters in zip(distribution_arr, parameter_arr):
            dist = distribution(xmin=xmin, xmax=xmax, parameters=parameters, discrete=False)
            total, _ = quad(lambda x: dist.pdf([x])[0], xmin, xmax)
            assert_allclose(total, 1, rtol=1e-6, err_msg=f'{dist.name} {parameters}')

        for distribution, parameters in zip(distribution_arr[:-1], parameter_arr):
            dist = distribution(xmin=xmin, xmax=xmax, parameters=parameters, discrete=True)
            total = np.sum(dist.pdf(np.arange(xmin, xmax + 1)))
            assert_allclose(total, 1, rtol=1e-6, err_msg=f'discrete {dist.name} {parameters}')


    def test_nested_comparison_with_xmax(self):
        """
        A power law is a truncated power law with Lambda = 0, so it can't
        have the higher likelihood of the two.
        """
        xmin, xmax = 1, 50

        # Evenly spaced quantiles of a power law with alpha = 2
        r = (np.arange(2000) + 0.5) / 2000
        data = 1 / (1 - r * (1 - 1 / xmax))

        fit = powerlaw.Fit(data, xmin=xmin, xmax=xmax, discrete=False, verbose=0)
        R, _ = fit.distribution_compare('power_law', 'truncated_power_law')

        # Leaves some room for the fit of Lambda stopping just short of 0
        assert R < 0.5
        assert_allclose(fit.power_law.alpha, 2, atol=0.01)


if __name__ == '__main__':
    unittest.main()
