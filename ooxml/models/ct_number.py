from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tuples import CtTuples
from ooxml.models.ct_x import CtX

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtNumber:
    class Meta:
        name = "CT_Number"

    tpls: list[CtTuples] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    x: list[CtX] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    v: float = field(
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
    in_value: int | None = field(
        default=None,
        metadata={
            "name": "in",
            "type": "Attribute",
        },
    )
    bc: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "length": 4,
            "format": "base16",
        },
    )
    fc: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "length": 4,
            "format": "base16",
        },
    )
    i: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    un: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    st: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    b: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
