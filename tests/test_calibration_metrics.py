import numpy as np
import pytest

from pytekt.metrics import brier_score_loss, calibration_curve


def test_brier_score_and_uniform_calibration():
    y = [0, 1, 1, 0]
    p = [0.0, 0.25, 0.75, 1.0]
    assert brier_score_loss(y, p) == pytest.approx(0.40625)
    observed, predicted = calibration_curve(y, p, n_bins=2)
    np.testing.assert_allclose(observed, [0.5, 0.5])
    np.testing.assert_allclose(predicted, [0.125, 0.875])


def test_quantile_calibration_omits_empty_bins():
    observed, predicted = calibration_curve([0, 1, 1], [0.2, 0.2, 0.8], n_bins=4, strategy="quantile")
    np.testing.assert_allclose(observed, [0.5, 1])
    np.testing.assert_allclose(predicted, [0.2, 0.8])


@pytest.mark.parametrize("y,p", [([], []), ([0], [0, 1]), ([2], [0.5]), ([1], [float('nan')]), ([1], [1.1]), ([[1]], [0.5])])
def test_invalid_inputs(y, p):
    with pytest.raises(ValueError):
        brier_score_loss(y, p)


@pytest.mark.parametrize("kwargs", [{"n_bins": 0}, {"n_bins": 1.5}, {"strategy": "unknown"}])
def test_invalid_binning(kwargs):
    with pytest.raises(ValueError):
        calibration_curve([0, 1], [0.1, 0.9], **kwargs)
