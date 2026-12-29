from __future__ import annotations

from dataclasses import dataclass, field

from .rental_availability_version_structure import (
    RentalAvailabilityVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RentalAvailability(RentalAvailabilityVersionStructure):
    """
    A summary of the status of the rental at a SITE at a given point on
    time. +v1.2.2.

    Attributes:
        id: Identifier of RENTAL AVAILABILITYS.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
