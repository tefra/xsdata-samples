from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_boolean_2 import CtBoolean2

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtExternalData:
    class Meta:
        name = "CT_ExternalData"

    auto_update: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "autoUpdate",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
