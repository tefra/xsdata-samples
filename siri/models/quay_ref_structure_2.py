from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class QuayRefStructure2:
    """
    Type for reference to a QUAY.
    """

    class Meta:
        name = "QuayRefStructure"

    value: str = field()
