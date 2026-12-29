from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_icon_set_type import StIconSetType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtIconFilter:
    class Meta:
        name = "CT_IconFilter"

    icon_set: StIconSetType = field(
        metadata={
            "name": "iconSet",
            "type": "Attribute",
        }
    )
    icon_id: int | None = field(
        default=None,
        metadata={
            "name": "iconId",
            "type": "Attribute",
        },
    )
