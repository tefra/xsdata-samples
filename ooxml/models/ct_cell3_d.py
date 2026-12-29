from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_bevel import CtBevel
from ooxml.models.ct_light_rig import CtLightRig
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.st_preset_material_type import StPresetMaterialType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtCell3D:
    class Meta:
        name = "CT_Cell3D"

    bevel: CtBevel = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    light_rig: CtLightRig | None = field(
        default=None,
        metadata={
            "name": "lightRig",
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
    prst_material: StPresetMaterialType = field(
        default=StPresetMaterialType.PLASTIC,
        metadata={
            "name": "prstMaterial",
            "type": "Attribute",
        },
    )
