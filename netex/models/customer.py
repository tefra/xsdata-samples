from __future__ import annotations

from dataclasses import dataclass, field

from .customer_version_structure import CustomerVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Customer(CustomerVersionStructure):
    """
    An identified person or organisation involved in a fare process.

    There may be a FARE CONTRACT between the CUSTOMER and the OPERATOR or
    the AUTHORITY ruling the consumption of services.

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
