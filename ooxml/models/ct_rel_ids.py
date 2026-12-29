from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtRelIds:
    class Meta:
        name = "CT_RelIds"

    dm: str = field(
        default="",
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
            "required": True,
        },
    )
    lo: str = field(
        default="",
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
            "required": True,
        },
    )
    qs: str = field(
        default="",
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
            "required": True,
        },
    )
    cs: str = field(
        default="",
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
            "required": True,
        },
    )
