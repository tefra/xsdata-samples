from __future__ import annotations

from dataclasses import dataclass, field

from .booking_policy_version_structure import BookingPolicyVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BookingPolicy(BookingPolicyVersionStructure):
    """
    The number and characteristics of persons entitled to use the public
    transport service instead of the original customer. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
