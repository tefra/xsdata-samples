from __future__ import annotations

from dataclasses import dataclass, field

from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OrderedVersionOfObjectRefStructure(VersionOfObjectRefStructure):
    """
    Type for a versioned reference to a NeTEx Object. -v2.0.

    Attributes:
        order: Order of element. -v2.0
    """

    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
