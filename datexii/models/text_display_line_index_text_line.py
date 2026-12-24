from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.text_line import TextLine

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class TextDisplayLineIndexTextLine:
    class Meta:
        name = "_TextDisplayLineIndexTextLine"

    text_line: TextLine = field(
        metadata={
            "name": "textLine",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    line_index: int = field(
        metadata={
            "name": "lineIndex",
            "type": "Attribute",
        }
    )
