from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.st_axis_type import StAxisType
from ooxml.models.st_element_type import StElementType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtPresentationOf:
    class Meta:
        name = "CT_PresentationOf"

    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    axis: list[StAxisType] = field(
        default_factory=lambda: [
            StAxisType.NONE,
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    pt_type: list[StElementType] = field(
        default_factory=lambda: [
            StElementType.ALL,
        ],
        metadata={
            "name": "ptType",
            "type": "Attribute",
            "tokens": True,
        },
    )
    hide_last_trans: list[bool] = field(
        default_factory=lambda: [
            True,
        ],
        metadata={
            "name": "hideLastTrans",
            "type": "Attribute",
            "tokens": True,
        },
    )
    st: list[int] = field(
        default_factory=lambda: [
            1,
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    cnt: list[int] = field(
        default_factory=lambda: [
            0,
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    step: list[int] = field(
        default_factory=lambda: [
            1,
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
