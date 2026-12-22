from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class RegionRefStructure:
    """
    Type for a Reference to identifier of Region.
    """

    value: str = field()
