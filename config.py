"""Central configuration for the satellite optical payload simulator."""

# Telescope and orbit
ALTITUDE_M = 500_000.0          # 500 km above mean sea level
APERTURE_M = 0.20               # 200 mm clear aperture
FOCAL_LENGTH_M = 1.0            # 1000 mm effective focal length
WAVELENGTH_M = 550e-9           # 550 nm (green visible light)

# Detector
PIXEL_SIZE_M = 5e-6             # 5 micrometres
DETECTOR_WIDTH_PX = 2048
DETECTOR_HEIGHT_PX = 2048
READ_NOISE_E = 3.0              # illustrative detector read noise, electrons RMS
MEAN_PHOTONS_PER_PIXEL = 500.0  # illustrative scene signal for the noise demo

# Synthetic scene
SCENE_SIZE = 256                # computational scene size; not the full 2048 x 2048 sensor
RANDOM_SEED = 7

# Py6S atmospheric scenario (illustrative, not measured Rwanda weather)
SOLAR_ZENITH_DEG = 30.0
SOLAR_AZIMUTH_DEG = 135.0
VIEW_ZENITH_DEG = 0.0
VIEW_AZIMUTH_DEG = 0.0
MONTH = 6
DAY = 21
AOT_550 = 0.15
GROUND_REFLECTANCE = 0.20
