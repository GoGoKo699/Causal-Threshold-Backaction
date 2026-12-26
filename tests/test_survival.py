"""Finite checks of the exact-readout phase-average survival theorem."""
import math
import unittest

import numpy as np


def entropy(probabilities):
    positive = probabilities[probabilities > 1e-14]
    return float(-np.dot(positive, np.log2(positive)))


def phases(d):
    return np.exp(2j * np.pi * np.outer(np.arange(d), np.arange(d)) / d)


class SurvivalTests(unittest.TestCase):
    def check_instrument(self, kraus, bins, g):
        """Test the effects on the selected charge basis for N=2m and a=m."""
        d = len(bins)
        q = np.arange(d)
        m = d - 1
        effects = kraus.conj().transpose(0, 2, 1) @ kraus
        np.testing.assert_allclose(effects.sum(axis=0), np.eye(d), atol=2e-13)
        first = []
        for j, effect in enumerate(effects):
            np.testing.assert_allclose(effect, np.diag((bins == j).astype(float)),
                                       atol=2e-13)
            first.append(q[bins == j].min())
        # The background is measured and reset. Only the classical answer
        # depends on b. The active Kraus operators stay fixed for all b.
        for b in range(m + 1):
            high = (np.array(first) + b > m)[bins]
            self.assertFalse(high[q + b <= m].any())
            self.assertTrue(high[q + b >= m + g].all())

    def test_bin_swap_and_phase_zero(self):
        g, count = 8, 16
        m = g * count
        d = m + 1
        bins = np.arange(d) // g
        identity = np.eye(d)
        maps = []
        for j in range(count):
            selected = (bins == j).astype(float)
            # The reflection interchanges the bin vector and the singleton.
            delta = selected / math.sqrt(g) - identity[m]
            swap = identity - np.outer(delta, delta)
            maps.append(swap * selected[None, :])
        maps.append(np.outer(identity[m], identity[m]))
        kraus = np.stack(maps)
        self.check_instrument(kraus, bins, g)
        f = np.sum(abs(kraus.diagonal(axis1=1, axis2=2))**2, axis=0)
        np.testing.assert_allclose(f[:m], 49 / 64, atol=1e-13)
        self.assertAlmostEqual(f[m], 1)

        prior = np.r_[np.full(m, 1 / m), 0.0]
        entropies = []
        for k, phase in enumerate(phases(d)):
            branches = kraus @ (phase * np.sqrt(prior))
            retained = branches.T @ branches.conj()
            record = branches @ branches.conj().T
            p = np.linalg.eigvalsh(retained)
            r = np.linalg.eigvalsh(record)
            self.assertAlmostEqual(p.sum(), 1)
            np.testing.assert_allclose(p, np.pad(r, (d - len(r), 0)), atol=2e-13)
            self.assertAlmostEqual(entropy(p), entropy(r), places=11)
            entropies.append(entropy(p))
            if k == 0:
                np.testing.assert_allclose(retained, maps[-1], atol=2e-13)

        # Even the weaker s=3/4 version is false for a predetermined phase.
        bound = 0.75 * math.log2(count) - (1 + 2 / math.e) / math.log(2)
        self.assertGreater(bound, 0)
        self.assertAlmostEqual(entropies[0], 0)
        self.assertLess(entropies[0], bound)
        self.assertGreater(np.mean(entropies), bound)
        self.assertAlmostEqual(np.mean(entropies), 3.6501734058, places=9)

    def test_complex_shifted_bins_and_nonuniform_prior(self):
        # Shift the measurement boundaries so two adjacent prior bins
        # can use the same record. A frame bound of one can then fail.
        rng = np.random.default_rng(9182)
        g, d = 4, 73
        q = np.arange(d)
        bins = q // g
        measured = (q + g // 2) // g
        maps = []
        for j in range(measured.max() + 1):
            raw = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
            basis, _ = np.linalg.qr(raw)
            angles = rng.uniform(-0.55, 0.55, d)
            unitary = (basis * np.exp(1j * angles)) @ basis.conj().T
            maps.append(unitary * (measured == j)[None, :])
        kraus = np.stack(maps)
        self.check_instrument(kraus, measured, g)
        prior = rng.uniform(0.5, 1.5, d)
        prior[(q + g // 2) // g % 2 == 0] *= 0.015
        prior[[2, 3, d - 1]] = 0
        prior /= prior.sum()
        masses = np.bincount(bins, weights=prior)
        weights = np.divide(prior, masses[bins], out=np.zeros(d), where=prior > 0)
        v = kraus.diagonal(axis1=1, axis2=2)
        f = np.sum(abs(v)**2, axis=0)
        frame = (v * weights) @ v.conj().T
        top = np.linalg.eigvalsh(frame)[-1]
        self.assertGreater(top, 1)
        self.assertLessEqual(top, 2 + 1e-12)

        # Evaluate the spectral inequality in the actual changing eigenbasis.
        y = v * np.sqrt(prior)
        L = np.zeros(d)
        active = prior > 0
        L[active] = -np.log(masses[bins[active]])
        mean_rows = np.zeros_like(y)
        entropies = []
        for phase in phases(d):
            branches = kraus @ (np.sqrt(prior) * phase)
            rho = branches @ branches.conj().T
            x = branches * phase.conj()
            mean_rows += x / d
            np.testing.assert_allclose(x @ x.conj().T, rho, atol=2e-13)
            lam, basis = np.linalg.eigh(rho)
            entropies.append(entropy(lam))
            t = 1 - np.log(np.maximum(lam, 1e-15))[:, None]
            X = basis.conj().T @ x
            Y = basis.conj().T @ y
            penalty = np.maximum(L * (L - t) / t, 0) * abs(Y)**2
            rhs = L * (2 * (X.conj() * Y).real - abs(Y)**2) - penalty
            self.assertTrue(np.all(t * abs(X)**2 >= rhs - 1e-12))
            self.assertTrue(np.all(penalty.sum(axis=1) <= 2 * lam / math.e + 1e-12))
        np.testing.assert_allclose(mean_rows, y, atol=2e-13)
        precise = np.dot(prior * f, L) / math.log(2)
        self.assertGreaterEqual(precise, f.min() * entropy(masses) - 1e-12)
        lower = precise - (1 + 2 / math.e) / math.log(2)
        self.assertGreater(lower, 0)
        self.assertGreaterEqual(np.mean(entropies), lower)


if __name__ == "__main__":
    unittest.main()
