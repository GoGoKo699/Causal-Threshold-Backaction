"""Small finite checks for the sine detector and the finite-lag converse."""
import math
import unittest

import numpy as np

from causal_threshold.core import (
    binary_entropy, binomial_prior, sine_entropy, sine_pointer_matrix, window_entropy,
)


class WideGapTests(unittest.TestCase):
    def test_lags_and_calibration(self):
        for g in (1, 2, 3, 7, 11):
            m = 2 * g + 1
            n = 2 * m
            a = m
            vectors = sine_pointer_matrix(n + 1, g)
            np.testing.assert_allclose(vectors[a + g:, :a + 1], 0)
            np.testing.assert_allclose(vectors[:a + g, a + g:], 0)
            theta = math.pi / (g + 1)
            gram = vectors.T @ vectors
            for d in range(n + 1):
                c = 0.0 if d >= g else (
                    (g - d) * math.cos(d * theta)
                    + math.sin((d + 1) * theta) / math.sin(theta)
                ) / (g + 1)
                np.testing.assert_allclose(gram.diagonal(d), c, atol=2e-14)
                if 0 < d < g:
                    length = 1 + m // d
                    k = math.ceil(g / d)
                    lhs = abs(gram[0, d]) * math.cos(math.pi / (length + 1))
                    self.assertLessEqual(lhs, math.cos(math.pi / (k + 1)) + 1e-14)

    def test_finite_detector(self):
        off = np.diag(np.ones(4) / math.sqrt(3), 1)
        gram = np.eye(5) + off + off.T
        values, basis = np.linalg.eigh(gram)
        self.assertAlmostEqual(values[0], 0.0)
        self.assertGreater(gram[0, 1], 0.5)
        vectors = np.sqrt(values[1:, None]) * basis[:, 1:].T
        np.testing.assert_allclose(vectors.T @ vectors, gram, atol=1e-14)
        q, _ = np.linalg.qr(vectors[:, :3])
        low = q @ q.T
        np.testing.assert_allclose(low @ vectors[:, :3], vectors[:, :3], atol=1e-14)
        np.testing.assert_allclose(low @ vectors[:, 4], 0, atol=1e-14)
        for b in range(3):
            np.testing.assert_allclose(gram[b:b + 3, b:b + 3], gram[:3, :3])

    def test_two_translates(self):
        p = [0.5, 0.5, 0]
        self.assertAlmostEqual(sine_entropy(p, 3), binary_entropy((1 - 2**-0.5) / 2))
        self.assertLess(sine_entropy(p, 3), window_entropy(p, 3))

    def test_projection_tails(self):
        for m, g in ((17, 9), (64, 22), (127, 45)):
            p = binomial_prior(m)
            v = sine_pointer_matrix(m + 1, g)
            w = v * np.sqrt(p)
            lam = np.linalg.svd(w, compute_uv=False) ** 2
            self.assertLessEqual(1 - lam[0], math.pi**2 * (m + 1) / (4 * (g + 1)**2))
            for k in (3, 5, 12, m):
                radius = math.sqrt(k * m)
                grid = m / 2 + np.linspace(-radius, radius, k - 1)
                points = np.unique(np.rint(np.r_[grid, m / 2]).clip(0, m).astype(int))
                q, _ = np.linalg.qr(v[:, points])
                lost = np.linalg.norm(w - q @ (q.T @ w))**2
                distances = np.min(abs(np.arange(m + 1)[:, None] - points), axis=1)
                self.assertLessEqual(sum(lam[k:]), lost + 1e-12)
                bound = (math.pi / (g + 1))**2 * (p @ (distances**2))
                self.assertLessEqual(lost, bound + 1e-12)
