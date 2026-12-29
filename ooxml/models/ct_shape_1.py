from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_adj_lst import CtAdjLst
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.st_layout_shape_type import StLayoutShapeType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtShape1:
    class Meta:
        name = "CT_Shape"

    adj_lst: CtAdjLst | None = field(
        default=None,
        metadata={
            "name": "adjLst",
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
    rot: float = field(
        default=0.0,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: StLayoutShapeType = field(
        default=StLayoutShapeType.NONE,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    blip: str = field(
        default="",
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
    z_order_off: int = field(
        default=0,
        metadata={
            "name": "zOrderOff",
            "type": "Attribute",
        },
    )
    hide_geom: bool = field(
        default=False,
        metadata={
            "name": "hideGeom",
            "type": "Attribute",
        },
    )
    lk_tx_entry: bool = field(
        default=False,
        metadata={
            "name": "lkTxEntry",
            "type": "Attribute",
        },
    )
    blip_phldr: bool = field(
        default=False,
        metadata={
            "name": "blipPhldr",
            "type": "Attribute",
        },
    )
