"""Run the complete satellite optical payload simulation."""

from scene import create_scene
from atmosphere import run_atmosphere
from telescope import calculate_basic_optics, calculate_poppy_psf
from optical_quality import calculate_prysm_quality
from detector import simulate_detector
from analysis import print_report, show_results


def main():
    print("Creating synthetic Earth scene...")
    scene = create_scene()

    print("Running Py6S atmospheric model...")
    atmosphere = run_atmosphere()

    print("Calculating telescope performance...")
    optics = calculate_basic_optics()

    print("Calculating diffraction PSF with POPPY...")
    poppy_psf = calculate_poppy_psf()

    print("Calculating wavefront, aberrated PSF and MTF with Prysm...")
    quality = calculate_prysm_quality()

    print("Simulating optical blur and detector noise...")
    optical_image, detector_image = simulate_detector(
        scene, poppy_psf
    )

    print_report(optics, atmosphere, quality)

    show_results(
        scene,
        poppy_psf,
        quality["ideal_psf"],
        quality["aberrated_psf"],
        optical_image,
        detector_image,
        quality,
    )


if __name__ == "__main__":
    main()

