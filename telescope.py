"""Diffraction and PSF model using POPPY."""

import numpy as np
import poppy
from config import APERTURE_M, FOCAL_LENGTH_M, WAVELENGTH_M, PIXEL_SIZE_M


def calculate_basic_optics():
    """Calculate first-order telescope and detector quantities."""
    focal_ratio = FOCAL_LENGTH_M / APERTURE_M
    rayleigh_rad = 1.22 * WAVELENGTH_M / APERTURE_M
    rayleigh_arcsec = rayleigh_rad * 206265.0
    gsd_m = 500_000.0 * PIXEL_SIZE_M / FOCAL_LENGTH_M

    sensor_width_m = 2048 * PIXEL_SIZE_M
    sensor_height_m = 2048 * PIXEL_SIZE_M
    hfov_rad = 2.0 * np.arctan(sensor_width_m / (2.0 * FOCAL_LENGTH_M))
    vfov_rad = 2.0 * np.arctan(sensor_height_m / (2.0 * FOCAL_LENGTH_M))

    return {
        "focal_ratio": focal_ratio,
        "rayleigh_arcsec": rayleigh_arcsec,
        "gsd_m": gsd_m,
        "sensor_width_mm": sensor_width_m * 1000.0,
        "sensor_height_mm": sensor_height_m * 1000.0,
        "hfov_deg": np.degrees(hfov_rad),
        "vfov_deg": np.degrees(vfov_rad),
    }


def calculate_poppy_psf():
    """Create a circular-aperture optical system and calculate its PSF.

    POPPY's detector pixel scale is specified in arcseconds per pixel.
    """
    pixel_scale_arcsec = (
        PIXEL_SIZE_M / FOCAL_LENGTH_M * 206265.0
    )

    optical_system = poppy.OpticalSystem(
        name="200 mm Earth-observation telescope",
        oversample=2,
        npix=256,
        pupil_diameter=APERTURE_M,
    )

    optical_system.add_pupil(
        poppy.CircularAperture(radius=APERTURE_M / 2.0)
    )

    optical_system.add_detector(
        pixelscale=pixel_scale_arcsec / 2.0,
        fov_pixels=128,
    )

    psf_hdul = optical_system.calc_psf(wavelength=WAVELENGTH_M)
    psf = np.asarray(psf_hdul[0].data, dtype=float)
    psf /= psf.sum()

    return psf
