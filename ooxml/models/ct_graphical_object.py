from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_graphical_object_data import CtGraphicalObjectData

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtGraphicalObject:
    class Meta:
        name = "CT_GraphicalObject"

    graphic_data: CtGraphicalObjectData = field(
        metadata={
            "name": "graphicData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
