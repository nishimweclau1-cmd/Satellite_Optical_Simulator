"""Atmospheric radiative-transfer model using Py6S.

Py6S is an interface to the separate 6S executable. Installing the Python
package alone is not sufficient: the 6S executable must also be installed
and discoverable by Py6S.
"""

from config import (
    WAVELENGTH_M, SOLAR_ZENITH_DEG, SOLAR_AZIMUTH_DEG,
    VIEW_ZENITH_DEG, VIEW_AZIMUTH_DEG, MONTH, DAY,
    AOT_550, GROUND_REFLECTANCE
)


def run_atmosphere():
    """Run one illustrative 6S atmospheric case.

    Returns a dictionary of reported outputs. If 6S is not configured,
    returns available=False rather than inventing atmospheric values.
    """
    try:
        from Py6S import (
            SixS, AtmosProfile, AeroProfile, GroundReflectance,
            Geometry, Altitudes, Wavelength
        )

        model = SixS()
        model.atmos_profile = AtmosProfile.PredefinedType(AtmosProfile.Tropical)
        model.aero_profile = AeroProfile.PredefinedType(AeroProfile.Continental)
        model.aot550 = AOT_550
        model.ground_reflectance = GroundReflectance.HomogeneousLambertian(
            GROUND_REFLECTANCE
        )

        model.geometry = Geometry.User()
        model.geometry.solar_z = SOLAR_ZENITH_DEG
        model.geometry.solar_a = SOLAR_AZIMUTH_DEG
        model.geometry.view_z = VIEW_ZENITH_DEG
        model.geometry.view_a = VIEW_AZIMUTH_DEG
        model.geometry.month = MONTH
        model.geometry.day = DAY

        model.altitudes = Altitudes()
        model.altitudes.set_target_sea_level()
        model.altitudes.set_sensor_satellite_level()

        # Py6S expects wavelength in micrometres, not metres.
        wavelength_um = WAVELENGTH_M * 1e6
        model.wavelength = Wavelength(wavelength_um)

        model.run()

        values = model.outputs.values
        return {
            "available": True,
            "pixel_radiance": values.get("pixel_radiance"),
            "apparent_radiance": values.get("apparent_radiance"),
            "total_gaseous_transmittance": values.get(
                "total_gaseous_transmittance"
            ),
            "raw_outputs": values,
        }

    except Exception as exc:
        return {
            "available": False,
            "reason": str(exc),
            "pixel_radiance": None,
            "apparent_radiance": None,
            "total_gaseous_transmittance": None,
        }
