from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class LevelRefStructure:
    """
    Type for reference to identifier of LEVEL.
    """

    value: str = field()
