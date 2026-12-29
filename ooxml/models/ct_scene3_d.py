from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_backdrop import CtBackdrop
from ooxml.models.ct_camera import CtCamera
from ooxml.models.ct_light_rig import CtLightRig
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtScene3D:
    class Meta:
        name = "CT_Scene3D"

    camera: CtCamera = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    light_rig: CtLightRig = field(
        metadata={
            "name": "lightRig",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    backdrop: CtBackdrop | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
