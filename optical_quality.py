
"""Wavefront, aberration, PSF and MTF analysis using Prysm.

The pupil model uses a circular aperture and an illustrative amount of
primary spherical aberration. This is a teaching model, not a prescription
for a manufactured telescope.
"""

import warnings

# Suppress pkg_resources deprecation warning
warnings.filterwarnings(
    "ignore",
    message="pkg_resources is deprecated as an API"
)

import numpy as np

from prysm.coordinates import make_xy_grid, cart_to_polar
from prysm.polynomials import zernike_nm
from prysm.propagation import Wavefront
from prysm.otf import mtf_from_psf

from config import APERTURE_M, FOCAL_LENGTH_M, WAVELENGTH_M


def calculate_prysm_quality(samples=256, aberration_rms_nm=25.0):

    """Calculate ideal and aberrated PSFs and their MTFs."""

    print("\nStarting PRYSM optical quality analysis...")

    # =====================================
    # STEP 1: DEFINE OPTICAL PARAMETERS
    # =====================================

    diameter_mm = APERTURE_M * 1000.0
    focal_length_mm = FOCAL_LENGTH_M * 1000.0
    wavelength_um = WAVELENGTH_M * 1e6

    print("Optical parameters loaded.")

    # =====================================
    # STEP 2: CREATE PUPIL GRID
    # =====================================

    x, y = make_xy_grid(
        samples,
        diameter=diameter_mm
    )

    dx_mm = float(x[0, 1] - x[0, 0])

    rho, theta = cart_to_polar(x, y)

    normalized_rho = rho / (diameter_mm / 2.0)

    pupil = (normalized_rho <= 1.0).astype(float)

    # =====================================
    # STEP 3: CALCULATE IDEAL WAVEFRONT
    # =====================================

    ideal_opd_nm = np.zeros_like(pupil)

    ideal_wavefront = Wavefront.from_amp_and_phase(
        pupil,
        ideal_opd_nm,
        wavelength_um,
        dx_mm
    )

    ideal_coherent_psf = ideal_wavefront.focus(
        focal_length_mm,
        Q=2
    )

    # Extract numerical PSF data
    ideal_psf = np.asarray(
        ideal_coherent_psf.intensity.data,
        dtype=float
    )

    # Obtain focal-plane sampling
    ideal_dx = ideal_coherent_psf.intensity.dx

    # Normalize PSF
    ideal_psf /= ideal_psf.sum()

    print("Ideal PSF calculated successfully.")

    # =====================================
    # STEP 4: CALCULATE ABERRATED WAVEFRONT
    # =====================================

    spherical_mode = zernike_nm(
        4,
        0,
        normalized_rho,
        theta
    )

    aberrated_opd_nm = (
        spherical_mode * aberration_rms_nm
    )

    aberrated_wavefront = Wavefront.from_amp_and_phase(
        pupil,
        aberrated_opd_nm,
        wavelength_um,
        dx_mm
    )

    aberrated_coherent_psf = aberrated_wavefront.focus(
        focal_length_mm,
        Q=2
    )

    # Extract numerical PSF data
    aberrated_psf = np.asarray(
        aberrated_coherent_psf.intensity.data,
        dtype=float
    )

    # Obtain focal-plane sampling
    aberrated_dx = aberrated_coherent_psf.intensity.dx

    # Normalize PSF
    aberrated_psf /= aberrated_psf.sum()

    print("Aberrated PSF calculated successfully.")

    # =====================================
    # STEP 5: CALCULATE IDEAL MTF
    # =====================================

    ideal_mtf = mtf_from_psf(
        ideal_psf,
        dx=ideal_dx
    )

    print("Ideal MTF calculated successfully.")

    # =====================================
    # STEP 6: CALCULATE ABERRATED MTF
    # =====================================

    aberrated_mtf = mtf_from_psf(
        aberrated_psf,
        dx=aberrated_dx
    )

    print("Aberrated MTF calculated successfully.")

    # =====================================
    # STEP 7: RETURN RESULTS
    # =====================================

    results = {
        "ideal_psf": ideal_psf,
        "aberrated_psf": aberrated_psf,
        "ideal_mtf": ideal_mtf,
        "aberrated_mtf": aberrated_mtf,
        "aberration_rms_nm": aberration_rms_nm,
    }

    print("\nPRYSM optical quality analysis completed!")

    return results


# =====================================
# OPTIONAL INDEPENDENT TEST
# =====================================

if __name__ == "__main__":

    results = calculate_prysm_quality()

    print("\nSIMULATION RESULTS")
    print("------------------")

    print("Ideal PSF shape:",
          results["ideal_psf"].shape)

    print("Aberrated PSF shape:",
          results["aberrated_psf"].shape)

    print("Ideal PSF maximum:",
          results["ideal_psf"].max())

    print("Aberrated PSF maximum:",
          results["aberrated_psf"].max())

    print("Aberration RMS:",
          results["aberration_rms_nm"], "nm")

    print("\nAll optical quality calculations completed.")
