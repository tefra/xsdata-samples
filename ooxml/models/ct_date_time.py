from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from ooxml.models.ct_x import CtX

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDateTime:
    class Meta:
        name = "CT_DateTime"

    x: list[CtX] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    v: XmlDateTime = field(
        metadata={
            "type": "Attribute",
        }
    )
    u: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    f: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    c: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cp: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
