from __future__ import annotations

from dataclasses import dataclass, field

from .round_trip_type_enumeration import RoundTripTypeEnumeration
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoundTripVersionStructure(UsageParameterVersionStructure):
    """
    Type for ROUND TRIP.

    Attributes:
        trip_type: Type of trip. (Single, return, return only). default
            is single.
        double_single_fare: Whether fare for return trip is simply
            double the single fare.
        short_trip: Whether trip is classified as a short trip for fare
            calculation.
        is_required: Whether return trip is required.
    """

    class Meta:
        name = "RoundTrip_VersionStructure"

    trip_type: RoundTripTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "TripType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "single",
        },
    )
    double_single_fare: bool | None = field(
        default=None,
        metadata={
            "name": "DoubleSingleFare",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_trip: bool | None = field(
        default=None,
        metadata={
            "name": "ShortTrip",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_required: bool | None = field(
        default=None,
        metadata={
            "name": "IsRequired",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
