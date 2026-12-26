from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class EndLine:
    class Meta:
        name = "end-line"
