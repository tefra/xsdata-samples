from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.capo import Capo
from musicxml.models.line_detail import LineDetail
from musicxml.models.staff_details_print_object import StaffDetailsPrintObject
from musicxml.models.staff_details_print_spacing import (
    StaffDetailsPrintSpacing,
)
from musicxml.models.staff_details_show_frets import StaffDetailsShowFrets
from musicxml.models.staff_lines import StaffLines
from musicxml.models.staff_size import StaffSize
from musicxml.models.staff_tuning import StaffTuning
from musicxml.models.staff_type import StaffType


@dataclass(kw_only=True)
class StaffDetails:
    class Meta:
        name = "staff-details"

    number: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    print_spacing: StaffDetailsPrintSpacing | None = field(
        default=None,
        metadata={
            "name": "print-spacing",
            "type": "Attribute",
        },
    )
    print_object: StaffDetailsPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    show_frets: StaffDetailsShowFrets | None = field(
        default=None,
        metadata={
            "name": "show-frets",
            "type": "Attribute",
        },
    )
    staff_type: StaffType | None = field(
        default=None,
        metadata={
            "name": "staff-type",
            "type": "Element",
        },
    )
    staff_lines: StaffLines | None = field(
        default=None,
        metadata={
            "name": "staff-lines",
            "type": "Element",
        },
    )
    line_detail: list[LineDetail] = field(
        default_factory=list,
        metadata={
            "name": "line-detail",
            "type": "Element",
        },
    )
    staff_tuning: list[StaffTuning] = field(
        default_factory=list,
        metadata={
            "name": "staff-tuning",
            "type": "Element",
        },
    )
    capo: Capo | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    staff_size: StaffSize | None = field(
        default=None,
        metadata={
            "name": "staff-size",
            "type": "Element",
        },
    )
