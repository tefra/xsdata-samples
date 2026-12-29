from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_categories import CtCategories
from ooxml.models.ct_description import CtDescription
from ooxml.models.ct_name import CtName
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtDiagramDefinitionHeader:
    class Meta:
        name = "CT_DiagramDefinitionHeader"

    title: list[CtName] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
            "min_occurs": 1,
        },
    )
    desc: list[CtDescription] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
            "min_occurs": 1,
        },
    )
    cat_lst: CtCategories | None = field(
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
    def_style: str = field(
        default="",
        metadata={
            "name": "defStyle",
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
