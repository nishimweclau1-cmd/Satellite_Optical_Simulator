"""Simple detector sampling and noise model."""

import numpy as np
from scipy.ndimage import zoom
from config import MEAN_PHOTONS_PER_PIXEL, READ_NOISE_E, RANDOM_SEED


def simulate_detector(scene, psf):
    """Blur the scene by the optical PSF, then add shot and read noise.

    This compact demo uses a computational scene and a normalized PSF.
    The PSF is resized to the scene grid for demonstration; this is not a
    detector-calibrated end-to-end radiometric model.
    """
    from scipy.signal import fftconvolve

    psf_small = zoom(
        psf,
        (
            scene.shape[0] / psf.shape[0],
            scene.shape[1] / psf.shape[1],
        ),
        order=1,
    )
    psf_small = np.maximum(psf_small, 0.0)
    psf_small /= psf_small.sum()

    optical_image = fftconvolve(scene, psf_small, mode="same")
    optical_image = np.clip(optical_image, 0.0, 1.0)

    rng = np.random.default_rng(RANDOM_SEED)
    expected_electrons = optical_image * MEAN_PHOTONS_PER_PIXEL
    shot_noisy = rng.poisson(expected_electrons).astype(float)
    read_noisy = rng.normal(
        0.0, READ_NOISE_E, size=scene.shape
    )

    detector_signal = shot_noisy + read_noisy
    detector_signal = np.clip(
        detector_signal / MEAN_PHOTONS_PER_PIXEL, 0.0, None
    )

    return optical_image, detector_signal
