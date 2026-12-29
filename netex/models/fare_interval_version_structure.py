from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class import NameOfClass
from .priceable_object_version_structure import PriceableObjectVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareIntervalVersionStructure(PriceableObjectVersionStructure):
    """
    Type for FARE INTERVAL.

    Attributes:
        name_of_class_of_unit: Name of implementation class associated
            with e.g. gDay, t.
    """

    class Meta:
        name = "FareInterval_VersionStructure"

    name_of_class_of_unit: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfClassOfUnit",
            "type": "Attribute",
        },
    )
