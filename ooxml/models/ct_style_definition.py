from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_scene3_d import CtScene3D
from ooxml.models.ct_sdcategories import CtSdcategories
from ooxml.models.ct_sddescription import CtSddescription
from ooxml.models.ct_sdname import CtSdname
from ooxml.models.ct_style_label import CtStyleLabel

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtStyleDefinition:
    class Meta:
        name = "CT_StyleDefinition"

    title: list[CtSdname] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    desc: list[CtSddescription] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    cat_lst: CtSdcategories | None = field(
        default=None,
        metadata={
            "name": "catLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    scene3d: CtScene3D | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    style_lbl: list[CtStyleLabel] = field(
        default_factory=list,
        metadata={
            "name": "styleLbl",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
            "min_occurs": 1,
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    unique_id: str = field(
        default="",
        metadata={
            "name": "uniqueId",
            "type": "Attribute",
        },
    )
    min_ver: str | None = field(
        default=None,
        metadata={
            "name": "minVer",
            "type": "Attribute",
        },
    )
