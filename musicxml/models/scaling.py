from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.millimeters import Millimeters
from musicxml.models.tenths import Tenths


@dataclass(kw_only=True)
class Scaling:
    class Meta:
        name = "scaling"

    millimeters: Millimeters = field(
        metadata={
            "type": "Element",
        }
    )
    tenths: Tenths = field(
        metadata={
            "type": "Element",
        }
    )
