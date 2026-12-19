from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.travelport.com/schema/universal_v52_0"


@dataclass(kw_only=True)
class ProviderReservationDetails:
    """
    Indicates the type of content in PNR,to retrieve the display only
    content use ProviderReservationDisplayDetailsReq.

    Parameters
    ----------
    provider_reservation_detail
        Provider Reservation data exists.
    custom_check
        Custom check data exists.
    provider_profile
        Provider Profile data exists.
    divide_details
        Divide Details data exists.
    enhanced_itin_modifiers
        Enhanced itinerary modifiers data exists
    integrated_content
        Integrated content data exists
    cruise
        Cruise data exists.
    rail_segment
        Rail Segment data exists.
    """

    class Meta:
        namespace = "http://www.travelport.com/schema/universal_v52_0"

    provider_reservation_detail: bool | None = field(
        default=None,
        metadata={
            "name": "ProviderReservationDetail",
            "type": "Attribute",
        },
    )
    custom_check: bool | None = field(
        default=None,
        metadata={
            "name": "CustomCheck",
            "type": "Attribute",
        },
    )
    provider_profile: bool | None = field(
        default=None,
        metadata={
            "name": "ProviderProfile",
            "type": "Attribute",
        },
    )
    divide_details: bool | None = field(
        default=None,
        metadata={
            "name": "DivideDetails",
            "type": "Attribute",
        },
    )
    enhanced_itin_modifiers: bool | None = field(
        default=None,
        metadata={
            "name": "EnhancedItinModifiers",
            "type": "Attribute",
        },
    )
    integrated_content: bool | None = field(
        default=None,
        metadata={
            "name": "IntegratedContent",
            "type": "Attribute",
        },
    )
    cruise: bool | None = field(
        default=None,
        metadata={
            "name": "Cruise",
            "type": "Attribute",
        },
    )
    rail_segment: bool | None = field(
        default=None,
        metadata={
            "name": "RailSegment",
            "type": "Attribute",
        },
    )
