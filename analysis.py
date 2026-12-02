"""Plots and summary reporting for the integrated simulator."""

import numpy as np
import matplotlib.pyplot as plt


def print_report(optics, atmosphere, quality):
    print("\n==============================================")
    print(" SATELLITE OPTICAL PAYLOAD SIMULATION REPORT")
    print("==============================================")
    print(f"Focal ratio:                 f/{optics['focal_ratio']:.2f}")
    print(f"Rayleigh limit:              {optics['rayleigh_arcsec']:.3f} arcsec")
    print(f"Ground sampling distance:    {optics['gsd_m']:.3f} m/pixel")
    print(f"Detector width:              {optics['sensor_width_mm']:.2f} mm")
    print(f"Horizontal FOV:              {optics['hfov_deg']:.4f} degrees")
    print(f"Vertical FOV:                {optics['vfov_deg']:.4f} degrees")
    print(f"Illustrative WFE:            {quality['aberration_rms_nm']:.1f} nm RMS")

    if atmosphere["available"]:
        print("\nPy6S atmospheric model: SUCCESS")
        print("Pixel radiance:", atmosphere["pixel_radiance"])
        print("Apparent radiance:", atmosphere["apparent_radiance"])
        print(
            "Total gaseous transmittance:",
            atmosphere["total_gaseous_transmittance"],
        )
    else:
        print("\nPy6S atmospheric model: NOT RUN")
        print("Reason:", atmosphere["reason"])
        print("The project continues, but no atmospheric result is assumed.")


def show_results(scene, poppy_psf, ideal_psf, aberrated_psf,
                 optical_image, detector_image, quality):
    fig, axes = plt.subplots(2, 3, figsize=(14, 9))

    axes[0, 0].imshow(scene, cmap="gray")
    axes[0, 0].set_title("Synthetic Earth Scene")

    axes[0, 1].imshow(poppy_psf, cmap="inferno")
    axes[0, 1].set_title("POPPY: Circular-Aperture PSF")

    axes[0, 2].imshow(ideal_psf, cmap="inferno")
    axes[0, 2].set_title("Prysm: Ideal PSF")

    axes[1, 0].imshow(aberrated_psf, cmap="inferno")
    axes[1, 0].set_title("Prysm: Aberrated PSF")

    axes[1, 1].imshow(optical_image, cmap="gray")
    axes[1, 1].set_title("Optically Blurred Scene")

    axes[1, 2].imshow(detector_image, cmap="gray")
    axes[1, 2].set_title("Detector Output with Noise")

    for ax in axes.flat:
        ax.set_xticks([])
        ax.set_yticks([])

    plt.tight_layout()

    # Plot a normalized horizontal cross-section of the two Prysm PSFs.
    plt.figure(figsize=(9, 4))
    row_i = ideal_psf.shape[0] // 2
    row_a = aberrated_psf.shape[0] // 2
    ideal_profile = ideal_psf[row_i, :]
    aberrated_profile = aberrated_psf[row_a, :]

    ideal_profile /= ideal_profile.max()
    aberrated_profile /= aberrated_profile.max()

    plt.plot(ideal_profile, label="Ideal")
    plt.plot(aberrated_profile, label="With spherical aberration")
    plt.xlabel("PSF sample")
    plt.ylabel("Normalized intensity")
    plt.title("Prysm PSF Cross-section")
    plt.grid(True)
    plt.legend()

    # Prysm MTF objects expose their sampled data.
    plt.figure(figsize=(9, 4))
    ideal_mtf_data = np.asarray(quality["ideal_mtf"].data)
    aberrated_mtf_data = np.asarray(quality["aberrated_mtf"].data)

    center_i = ideal_mtf_data.shape[0] // 2
    center_a = aberrated_mtf_data.shape[0] // 2

    ideal_mtf_profile = ideal_mtf_data[center_i, :]
    aberrated_mtf_profile = aberrated_mtf_data[center_a, :]

    plt.plot(ideal_mtf_profile, label="Ideal MTF")
    plt.plot(aberrated_mtf_profile, label="Aberrated MTF")
    plt.xlabel("Spatial-frequency sample")
    plt.ylabel("MTF")
    plt.title("Prysm: Ideal vs Aberrated MTF")
    plt.grid(True)
    plt.legend()

    plt.show()
