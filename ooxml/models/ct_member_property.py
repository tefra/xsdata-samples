from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMemberProperty:
    class Meta:
        name = "CT_MemberProperty"

    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    show_cell: bool = field(
        default=False,
        metadata={
            "name": "showCell",
            "type": "Attribute",
        },
    )
    show_tip: bool = field(
        default=False,
        metadata={
            "name": "showTip",
            "type": "Attribute",
        },
    )
    show_as_caption: bool = field(
        default=False,
        metadata={
            "name": "showAsCaption",
            "type": "Attribute",
        },
    )
    name_len: int | None = field(
        default=None,
        metadata={
            "name": "nameLen",
            "type": "Attribute",
        },
    )
    p_pos: int | None = field(
        default=None,
        metadata={
            "name": "pPos",
            "type": "Attribute",
        },
    )
    p_len: int | None = field(
        default=None,
        metadata={
            "name": "pLen",
            "type": "Attribute",
        },
    )
    level: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    field_value: int = field(
        metadata={
            "name": "field",
            "type": "Attribute",
        }
    )
