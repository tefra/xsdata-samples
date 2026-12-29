from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPcdkpi:
    class Meta:
        name = "CT_PCDKPI"

    unique_name: str = field(
        metadata={
            "name": "uniqueName",
            "type": "Attribute",
        }
    )
    caption: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    display_folder: str | None = field(
        default=None,
        metadata={
            "name": "displayFolder",
            "type": "Attribute",
        },
    )
    measure_group: str | None = field(
        default=None,
        metadata={
            "name": "measureGroup",
            "type": "Attribute",
        },
    )
    parent: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    goal: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    status: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    trend: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    weight: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    time: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
