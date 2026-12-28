from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.accordion_high import AccordionHigh
from musicxml.models.accordion_low import AccordionLow
from musicxml.models.accordion_middle import AccordionMiddle
from musicxml.models.accordion_registration_halign import (
    AccordionRegistrationHalign,
)
from musicxml.models.accordion_registration_valign import (
    AccordionRegistrationValign,
)


@dataclass(kw_only=True)
class AccordionRegistration:
    class Meta:
        name = "accordion-registration"

    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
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
    valign: AccordionRegistrationValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: AccordionRegistrationHalign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    font_weight: str | None = field(
        default=None,
        metadata={
            "name": "font-weight",
            "type": "Attribute",
        },
    )
    font_size: str | None = field(
        default=None,
        metadata={
            "name": "font-size",
            "type": "Attribute",
        },
    )
    font_style: str | None = field(
        default=None,
        metadata={
            "name": "font-style",
            "type": "Attribute",
        },
    )
    font_family: str | None = field(
        default=None,
        metadata={
            "name": "font-family",
            "type": "Attribute",
        },
    )
    relative_y: str | None = field(
        default=None,
        metadata={
            "name": "relative-y",
            "type": "Attribute",
        },
    )
    relative_x: str | None = field(
        default=None,
        metadata={
            "name": "relative-x",
            "type": "Attribute",
        },
    )
    default_y: str | None = field(
        default=None,
        metadata={
            "name": "default-y",
            "type": "Attribute",
        },
    )
    accordion_high: AccordionHigh | None = field(
        default=None,
        metadata={
            "name": "accordion-high",
            "type": "Element",
        },
    )
    accordion_middle: AccordionMiddle | None = field(
        default=None,
        metadata={
            "name": "accordion-middle",
            "type": "Element",
        },
    )
    accordion_low: AccordionLow | None = field(
        default=None,
        metadata={
            "name": "accordion-low",
            "type": "Element",
        },
    )
