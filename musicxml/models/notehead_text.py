from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.accidental_text import AccidentalText
from musicxml.models.display_text import DisplayText


@dataclass(kw_only=True)
class NoteheadText:
    class Meta:
        name = "notehead-text"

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
                "min_occurs": 1,
            },
        )
    )
