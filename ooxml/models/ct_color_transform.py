from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ctcategories import CtCtcategories
from ooxml.models.ct_ctdescription import CtCtdescription
from ooxml.models.ct_ctname import CtCtname
from ooxml.models.ct_ctstyle_label import CtCtstyleLabel
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtColorTransform:
    class Meta:
        name = "CT_ColorTransform"

    title: list[CtCtname] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    desc: list[CtCtdescription] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    cat_lst: CtCtcategories | None = field(
        default=None,
        metadata={
            "name": "catLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    style_lbl: list[CtCtstyleLabel] = field(
        default_factory=list,
        metadata={
            "name": "styleLbl",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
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
