from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMetadataStringIndex:
    class Meta:
        name = "CT_MetadataStringIndex"

    x: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    s: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
