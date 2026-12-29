from __future__ import annotations

from dataclasses import dataclass, field

from .pricing_parameter_set_versioned_structure import (
    PricingParameterSetVersionedStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PricingParameterSet(PricingParameterSetVersionedStructure):
    """
    Parameters governing the calculation of fares.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
