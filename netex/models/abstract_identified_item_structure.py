from __future__ import annotations

from dataclasses import dataclass, field

from .abstract_item_structure import AbstractItemStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AbstractIdentifiedItemStructure(AbstractItemStructure):
    """
    Type for an Activity that can be referenced.

    Attributes:
        item_identifier: Identifier of item.
    """

    item_identifier: str | None = field(
        default=None,
        metadata={
            "name": "ItemIdentifier",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
