from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDrawingHf:
    class Meta:
        name = "CT_DrawingHF"

    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
    lho: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lhe: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lhf: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cho: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    che: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    chf: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rho: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rhe: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rhf: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lfo: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lfe: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lff: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cfo: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cfe: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cff: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rfo: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rfe: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rff: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
