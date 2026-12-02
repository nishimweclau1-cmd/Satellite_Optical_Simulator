"""Create a simple synthetic Earth-observation target."""

import numpy as np
from config import SCENE_SIZE, RANDOM_SEED


def create_scene():
    """Return a 2-D reflectance-like scene with several recognizable targets.

    Values are dimensionless illustrative reflectances, not real image data.
    """
    n = SCENE_SIZE
    scene = np.full((n, n), 0.12, dtype=float)

    # Broad vegetation-like region
    scene[25:125, 20:115] = 0.25

    # Bright rectangular built-up target
    scene[70:175, 145:230] = 0.38

    # Dark water-like feature
    yy, xx = np.ogrid[:n, :n]
    lake = ((xx - 65) ** 2 / 28**2 + (yy - 190) ** 2 / 42**2) <= 1
    scene[lake] = 0.06

    # Narrow high-contrast road
    for k in range(35, 220):
        col = int(0.55 * k + 35)
        if 0 <= col < n:
            scene[k, max(0, col - 2):min(n, col + 3)] = 0.48

    # Small bright targets
    scene[35:48, 175:188] = 0.65
    scene[195:210, 195:210] = 0.55

    # Small deterministic texture so the image is not perfectly uniform
    rng = np.random.default_rng(RANDOM_SEED)
    scene += rng.normal(0.0, 0.004, scene.shape)

    return np.clip(scene, 0.0, 1.0)
