from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.measure_layout import MeasureLayout
from musicxml.models.measure_numbering import MeasureNumbering
from musicxml.models.page_layout import PageLayout
from musicxml.models.part_abbreviation_display import PartAbbreviationDisplay
from musicxml.models.part_name_display import PartNameDisplay
from musicxml.models.print_new_page import PrintNewPage
from musicxml.models.print_new_system import PrintNewSystem
from musicxml.models.staff_layout import StaffLayout
from musicxml.models.system_layout import SystemLayout


@dataclass(kw_only=True)
class Print:
    class Meta:
        name = "print"

    staff_spacing: str | None = field(
        default=None,
        metadata={
            "name": "staff-spacing",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    page_number: str | None = field(
        default=None,
        metadata={
            "name": "page-number",
            "type": "Attribute",
        },
    )
    blank_page: str | None = field(
        default=None,
        metadata={
            "name": "blank-page",
            "type": "Attribute",
        },
    )
    new_page: PrintNewPage | None = field(
        default=None,
        metadata={
            "name": "new-page",
            "type": "Attribute",
        },
    )
    new_system: PrintNewSystem | None = field(
        default=None,
        metadata={
            "name": "new-system",
            "type": "Attribute",
        },
    )
    page_layout: PageLayout | None = field(
        default=None,
        metadata={
            "name": "page-layout",
            "type": "Element",
        },
    )
    system_layout: SystemLayout | None = field(
        default=None,
        metadata={
            "name": "system-layout",
            "type": "Element",
        },
    )
    staff_layout: list[StaffLayout] = field(
        default_factory=list,
        metadata={
            "name": "staff-layout",
            "type": "Element",
        },
    )
    measure_layout: MeasureLayout | None = field(
        default=None,
        metadata={
            "name": "measure-layout",
            "type": "Element",
        },
    )
    measure_numbering: MeasureNumbering | None = field(
        default=None,
        metadata={
            "name": "measure-numbering",
            "type": "Element",
        },
    )
    part_name_display: PartNameDisplay | None = field(
        default=None,
        metadata={
            "name": "part-name-display",
            "type": "Element",
        },
    )
    part_abbreviation_display: PartAbbreviationDisplay | None = field(
        default=None,
        metadata={
            "name": "part-abbreviation-display",
            "type": "Element",
        },
    )
