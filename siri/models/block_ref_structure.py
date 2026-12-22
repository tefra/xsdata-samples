from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class BlockRefStructure:
    """
    Type for reference to a BLOCK.
    """

    value: str = field()
