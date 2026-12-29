from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_sphere_coords import CtSphereCoords
from ooxml.models.st_preset_camera_type import StPresetCameraType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtCamera:
    class Meta:
        name = "CT_Camera"

    rot: CtSphereCoords | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    prst: StPresetCameraType = field(
        metadata={
            "type": "Attribute",
        }
    )
    fov: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 10800000,
        },
    )
    zoom: int | str = field(
        default="100%",
        metadata={
            "type": "Attribute",
        },
    )
