from __future__ import annotations

from dataclasses import dataclass, field

from .abstract_item_structure import AbstractItemStructure
from .item_ref_structure import ItemRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AbstractReferencingItemStructure(AbstractItemStructure):
    """
    Type for an Activity that references a previous Activity.

    Attributes:
        item_ref: Reference to an Activity Element of a delivery.
    """

    item_ref: ItemRefStructure | None = field(
        default=None,
        metadata={
            "name": "ItemRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
