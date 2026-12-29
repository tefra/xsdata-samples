from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ctcategories import CtCtcategories
from ooxml.models.ct_ctdescription import CtCtdescription
from ooxml.models.ct_ctname import CtCtname
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtColorTransformHeader:
    class Meta:
        name = "CT_ColorTransformHeader"

    title: list[CtCtname] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
            "min_occurs": 1,
        },
    )
    desc: list[CtCtdescription] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
            "min_occurs": 1,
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
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    unique_id: str = field(
        metadata={
            "name": "uniqueId",
            "type": "Attribute",
        }
    )
    min_ver: str | None = field(
        default=None,
        metadata={
            "name": "minVer",
            "type": "Attribute",
        },
    )
    res_id: int = field(
        default=0,
        metadata={
            "name": "resId",
            "type": "Attribute",
        },
    )
