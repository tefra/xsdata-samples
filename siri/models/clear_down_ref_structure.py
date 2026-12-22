from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ClearDownRefStructure:
    """
    Reference Cleardown identifier of a stop.
    """

    value: str = field()
