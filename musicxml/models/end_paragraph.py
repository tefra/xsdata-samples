from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class EndParagraph:
    class Meta:
        name = "end-paragraph"
