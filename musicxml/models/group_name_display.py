from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.accidental_text import AccidentalText
from musicxml.models.display_text import DisplayText
from musicxml.models.group_name_display_print_object import (
    GroupNameDisplayPrintObject,
)


@dataclass(kw_only=True)
class GroupNameDisplay:
    class Meta:
        name = "group-name-display"

    print_object: GroupNameDisplayPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    display_text_or_accidental_text: list[DisplayText | AccidentalText] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "display-text",
                        "type": DisplayText,
                    },
                    {
                        "name": "accidental-text",
                        "type": AccidentalText,
                    },
                ),
            },
        )
    )
