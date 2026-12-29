from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtHeaderFooter3:
    class Meta:
        name = "CT_HeaderFooter"

    odd_header: str | None = field(
        default=None,
        metadata={
            "name": "oddHeader",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    odd_footer: str | None = field(
        default=None,
        metadata={
            "name": "oddFooter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    even_header: str | None = field(
        default=None,
        metadata={
            "name": "evenHeader",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    even_footer: str | None = field(
        default=None,
        metadata={
            "name": "evenFooter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    first_header: str | None = field(
        default=None,
        metadata={
            "name": "firstHeader",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    first_footer: str | None = field(
        default=None,
        metadata={
            "name": "firstFooter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    different_odd_even: bool = field(
        default=False,
        metadata={
            "name": "differentOddEven",
            "type": "Attribute",
        },
    )
    different_first: bool = field(
        default=False,
        metadata={
            "name": "differentFirst",
            "type": "Attribute",
        },
    )
    scale_with_doc: bool = field(
        default=True,
        metadata={
            "name": "scaleWithDoc",
            "type": "Attribute",
        },
    )
    align_with_margins: bool = field(
        default=True,
        metadata={
            "name": "alignWithMargins",
            "type": "Attribute",
        },
    )
