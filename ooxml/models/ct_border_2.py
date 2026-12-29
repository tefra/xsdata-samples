from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_border_pr import CtBorderPr

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtBorder2:
    class Meta:
        name = "CT_Border"

    start: CtBorderPr | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    end: CtBorderPr | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    left: CtBorderPr | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    right: CtBorderPr | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    top: CtBorderPr | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    bottom: CtBorderPr | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    diagonal: CtBorderPr | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    vertical: CtBorderPr | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    horizontal: CtBorderPr | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    diagonal_up: bool | None = field(
        default=None,
        metadata={
            "name": "diagonalUp",
            "type": "Attribute",
        },
    )
    diagonal_down: bool | None = field(
        default=None,
        metadata={
            "name": "diagonalDown",
            "type": "Attribute",
        },
    )
    outline: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
