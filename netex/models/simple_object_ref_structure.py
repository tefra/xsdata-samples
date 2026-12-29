from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SimpleObjectRefStructure:
    """
    Type for a simple object reference.

    Attributes:
        value:
        ref: Identifier of referenced entity.
    """

    value: str = field()
    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
