from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtHyperlink3:
    class Meta:
        name = "CT_Hyperlink"

    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
    location: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    tooltip: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    display: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
