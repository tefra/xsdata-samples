from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class LineRefStructure:
    """
    Type for reference to a LINE.
    """

    value: str = field()
