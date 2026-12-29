from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtHeaderFooter1:
    class Meta:
        name = "CT_HeaderFooter"

    odd_header: str | None = field(
        default=None,
        metadata={
            "name": "oddHeader",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    odd_footer: str | None = field(
        default=None,
        metadata={
            "name": "oddFooter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    even_header: str | None = field(
        default=None,
        metadata={
            "name": "evenHeader",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    even_footer: str | None = field(
        default=None,
        metadata={
            "name": "evenFooter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    first_header: str | None = field(
        default=None,
        metadata={
            "name": "firstHeader",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    first_footer: str | None = field(
        default=None,
        metadata={
            "name": "firstFooter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    align_with_margins: bool = field(
        default=True,
        metadata={
            "name": "alignWithMargins",
            "type": "Attribute",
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
