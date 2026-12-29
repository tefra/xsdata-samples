from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_categories import CtCategories
from ooxml.models.ct_description import CtDescription
from ooxml.models.ct_layout_node import CtLayoutNode
from ooxml.models.ct_name import CtName
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_sample_data import CtSampleData

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtDiagramDefinition:
    class Meta:
        name = "CT_DiagramDefinition"

    title: list[CtName] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    desc: list[CtDescription] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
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
    samp_data: CtSampleData | None = field(
        default=None,
        metadata={
            "name": "sampData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    style_data: CtSampleData | None = field(
        default=None,
        metadata={
            "name": "styleData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    clr_data: CtSampleData | None = field(
        default=None,
        metadata={
            "name": "clrData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    layout_node: CtLayoutNode = field(
        metadata={
            "name": "layoutNode",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        }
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
    def_style: str = field(
        default="",
        metadata={
            "name": "defStyle",
            "type": "Attribute",
        },
    )
