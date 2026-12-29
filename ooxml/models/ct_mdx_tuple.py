from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_metadata_string_index import CtMetadataStringIndex

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMdxTuple:
    class Meta:
        name = "CT_MdxTuple"

    n: list[CtMetadataStringIndex] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    c: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    ct: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    si: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fi: int | None = field(
        default=None,
        metadata={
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
    u: bool = field(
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
