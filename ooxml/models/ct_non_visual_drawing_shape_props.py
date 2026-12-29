from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_shape_locking import CtShapeLocking

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtNonVisualDrawingShapeProps:
    class Meta:
        name = "CT_NonVisualDrawingShapeProps"

    sp_locks: CtShapeLocking | None = field(
        default=None,
        metadata={
            "name": "spLocks",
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
    tx_box: bool = field(
        default=False,
        metadata={
            "name": "txBox",
            "type": "Attribute",
        },
    )
