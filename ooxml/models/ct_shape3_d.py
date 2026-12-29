from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_bevel import CtBevel
from ooxml.models.ct_color_1 import CtColor1
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.st_preset_material_type import StPresetMaterialType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtShape3D:
    class Meta:
        name = "CT_Shape3D"

    bevel_t: CtBevel | None = field(
        default=None,
        metadata={
            "name": "bevelT",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    bevel_b: CtBevel | None = field(
        default=None,
        metadata={
            "name": "bevelB",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    extrusion_clr: CtColor1 | None = field(
        default=None,
        metadata={
            "name": "extrusionClr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    contour_clr: CtColor1 | None = field(
        default=None,
        metadata={
            "name": "contourClr",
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
    z: int | str = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    extrusion_h: int = field(
        default=0,
        metadata={
            "name": "extrusionH",
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 27273042316900,
        },
    )
    contour_w: int = field(
        default=0,
        metadata={
            "name": "contourW",
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 27273042316900,
        },
    )
    prst_material: StPresetMaterialType = field(
        default=StPresetMaterialType.WARM_MATTE,
        metadata={
            "name": "prstMaterial",
            "type": "Attribute",
        },
    )
