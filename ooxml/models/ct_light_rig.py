from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_sphere_coords import CtSphereCoords
from ooxml.models.st_light_rig_direction import StLightRigDirection
from ooxml.models.st_light_rig_type import StLightRigType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtLightRig:
    class Meta:
        name = "CT_LightRig"

    rot: CtSphereCoords | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    rig: StLightRigType = field(
        metadata={
            "type": "Attribute",
        }
    )
    dir: StLightRigDirection = field(
        metadata={
            "type": "Attribute",
        }
    )
