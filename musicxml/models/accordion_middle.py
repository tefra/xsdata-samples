from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class AccordionMiddle:
    class Meta:
        name = "accordion-middle"

    value: str = field()
