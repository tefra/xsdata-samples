from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ExternalObjectRefStructure:
    """
    Type for a reference.to an external object.

    Attributes:
        value:
        type_value: Type of reference.
        ref: Reference to an entity in an external system.
    """

    value: str = field()
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
