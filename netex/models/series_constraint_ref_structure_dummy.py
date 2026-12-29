from __future__ import annotations

from dataclasses import dataclass, field

from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SeriesConstraintRefStructureDummy(PriceableObjectRefStructure):
    """
    Extending type for Reference to a SERIES CONSTRAINT.

    Attributes:
        order: order of constraint. -v2.0
    """

    class Meta:
        name = "SeriesConstraintRefStructure_Dummy"

    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
