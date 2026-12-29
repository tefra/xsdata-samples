from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCol:
    class Meta:
        name = "CT_Col"

    min: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    max: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    width: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    style: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    hidden: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    best_fit: bool = field(
        default=False,
        metadata={
            "name": "bestFit",
            "type": "Attribute",
        },
    )
    custom_width: bool = field(
        default=False,
        metadata={
            "name": "customWidth",
            "type": "Attribute",
        },
    )
    phonetic: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    outline_level: int = field(
        default=0,
        metadata={
            "name": "outlineLevel",
            "type": "Attribute",
        },
    )
    collapsed: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
