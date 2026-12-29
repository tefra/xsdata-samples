from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_sdcategories import CtSdcategories
from ooxml.models.ct_sddescription import CtSddescription
from ooxml.models.ct_sdname import CtSdname

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtStyleDefinitionHeader:
    class Meta:
        name = "CT_StyleDefinitionHeader"

    title: list[CtSdname] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
            "min_occurs": 1,
        },
    )
    desc: list[CtSddescription] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
            "min_occurs": 1,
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
