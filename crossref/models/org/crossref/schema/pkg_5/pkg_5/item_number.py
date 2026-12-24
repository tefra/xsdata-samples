from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class ItemNumber:
    """
    A publisher-assigned number that uniquely identifies the item being
    registered.
    """

    class Meta:
        name = "item_number"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 1,
            "max_length": 32,
        }
    )
    item_number_type: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
