SATELLITE OPTICAL PAYLOAD SIMULATOR
===================================

PROJECT BASELINE
- Orbit altitude: 500 km
- Telescope aperture: 0.20 m
- Focal length: 1.0 m
- Wavelength: 550 nm
- Detector pixel pitch: 5 micrometres
- Detector format: 2048 x 2048 pixels

FILES
-----
main.py             Runs the integrated simulation.
config.py           Contains the shared engineering parameters.
scene.py            Creates an illustrative synthetic Earth scene.
atmosphere.py       Runs atmospheric radiative transfer using Py6S.
telescope.py        Calculates first-order optics and POPPY PSF.
optical_quality.py  Uses Prysm for wavefront, aberrated PSF and MTF.
detector.py         Adds a simplified detector noise model.
analysis.py         Prints results and displays plots.
requirements.txt    Python package dependencies.

WINDOWS / PYTHON IDLE SETUP
---------------------------
1. Extract this ZIP file.
2. Open Command Prompt.
3. Change directory to the extracted Satellite_Optical_Simulator folder.
   Example:
       cd Desktop\Satellite_Optical_Simulator
4. Install the Python packages:
       python -m pip install -r requirements.txt
5. Open IDLE.
6. In IDLE, use File > Open and open main.py.
7. Run with F5.

IMPORTANT PY6S REQUIREMENT
-------------------------
Py6S is a Python interface to the separate 6S radiative-transfer executable.
Installing the Py6S Python package does NOT by itself install the 6S
executable. Configure a working 6S executable and ensure Py6S can find it.

If Py6S cannot run, the project reports that clearly and continues with
the optical simulation. It does not invent atmospheric outputs.

MODEL LIMITATIONS
-----------------
This is an educational integrated model, not a flight-qualified or
radiometrically calibrated instrument simulator.

- The Earth scene is synthetic and its values are illustrative reflectances.
- Py6S is configured for an illustrative tropical atmosphere, continental
  aerosol, selected solar/view geometry and 550 nm wavelength. These are
  scenario assumptions, not measured atmospheric conditions over Rwanda.
- POPPY models an ideal circular pupil diffraction PSF.
- Prysm models an ideal pupil and an illustrative primary spherical
  aberration. The Zernike coefficient is a teaching input, not a measured
  telescope wavefront.
- The compact detector demonstration resizes the PSF to the synthetic
  scene grid. It is not yet a physically sampled focal-plane image chain.
- The POPPY and Prysm PSFs are independently calculated implementations;
  they are not expected to be pixel-for-pixel identical because their
  sampling conventions differ.
- The Py6S radiance output is reported separately. It is not yet applied
  as a calibrated per-pixel radiometric transformation to the synthetic
  scene.
- Earth curvature, off-nadir geometry, spectral response, optical
  transmission, detector quantum efficiency, full-well capacity, dark
  current, jitter, stray light and measured aberrations are not included.

The model is intended for learning the roles of each library and how
separate engineering modules can be connected into one project.
