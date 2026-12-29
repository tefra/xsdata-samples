from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_track_change import CtTrackChange
from ooxml.models.ct_track_change_numbering import CtTrackChangeNumbering

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtNumPr:
    class Meta:
        name = "CT_NumPr"

    ilvl: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    num_id: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "numId",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    numbering_change: CtTrackChangeNumbering | None = field(
        default=None,
        metadata={
            "name": "numberingChange",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    ins: CtTrackChange | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
