from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .booking_method_enumeration import BookingMethodEnumeration
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BookingPolicyVersionStructure(UsageParameterVersionStructure):
    """
    Type for BOOKING POLICY.

    Attributes:
        booking_methods: Booking methods allowed. +v1.2.2
    """

    class Meta:
        name = "BookingPolicy_VersionStructure"

    booking_methods: Sequence[BookingMethodEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "BookingMethods",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
