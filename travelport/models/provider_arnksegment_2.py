from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.type_non_air_reservation_ref_3 import (
    TypeNonAirReservationRef3,
)
from travelport.models.type_segment_ref_3 import TypeSegmentRef3

__NAMESPACE__ = "http://www.travelport.com/schema/common_v32_0"


@dataclass(kw_only=True)
class ProviderArnksegment2:
    """
    Represents host ARNK segments.

    Parameters
    ----------
    previous_segment
    next_segment
    key
    provider_reservation_info_ref
        Provider reservation reference key.
    """

    class Meta:
        name = "ProviderARNKSegment"
        namespace = "http://www.travelport.com/schema/common_v32_0"

    previous_segment: ProviderArnksegment2.PreviousSegment | None = field(
        default=None,
        metadata={
            "name": "PreviousSegment",
            "type": "Element",
        },
    )
    next_segment: ProviderArnksegment2.NextSegment | None = field(
        default=None,
        metadata={
            "name": "NextSegment",
            "type": "Element",
        },
    )
    key: str | None = field(
        default=None,
        metadata={
            "name": "Key",
            "type": "Attribute",
        },
    )
    provider_reservation_info_ref: str | None = field(
        default=None,
        metadata={
            "name": "ProviderReservationInfoRef",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class PreviousSegment:
        """
        Parameters
        ----------
        air_segment_ref
            Reference to AirSegment from an Air Reservation.
        hotel_reservation_ref
            Specify the locator code of Hotel reservation.
        vehicle_reservation_ref
            Specify the locator code of Vehicle reservation.
        passive_segment_ref
            Reference to PassiveSegment from a Passive Reservation.
        """

        air_segment_ref: TypeSegmentRef3 | None = field(
            default=None,
            metadata={
                "name": "AirSegmentRef",
                "type": "Element",
            },
        )
        hotel_reservation_ref: TypeNonAirReservationRef3 | None = field(
            default=None,
            metadata={
                "name": "HotelReservationRef",
                "type": "Element",
            },
        )
        vehicle_reservation_ref: TypeNonAirReservationRef3 | None = field(
            default=None,
            metadata={
                "name": "VehicleReservationRef",
                "type": "Element",
            },
        )
        passive_segment_ref: TypeSegmentRef3 | None = field(
            default=None,
            metadata={
                "name": "PassiveSegmentRef",
                "type": "Element",
            },
        )

    @dataclass(kw_only=True)
    class NextSegment:
        """
        Parameters
        ----------
        air_segment_ref
            Reference to AirSegment from an Air Reservation.
        hotel_reservation_ref
            Specify the locator code of Hotel reservation.
        vehicle_reservation_ref
            Specify the locator code of Vehicle reservation.
        passive_segment_ref
            Reference to PassiveSegment from a Passive Reservation.
        """

        air_segment_ref: TypeSegmentRef3 | None = field(
            default=None,
            metadata={
                "name": "AirSegmentRef",
                "type": "Element",
            },
        )
        hotel_reservation_ref: TypeNonAirReservationRef3 | None = field(
            default=None,
            metadata={
                "name": "HotelReservationRef",
                "type": "Element",
            },
        )
        vehicle_reservation_ref: TypeNonAirReservationRef3 | None = field(
            default=None,
            metadata={
                "name": "VehicleReservationRef",
                "type": "Element",
            },
        )
        passive_segment_ref: TypeSegmentRef3 | None = field(
            default=None,
            metadata={
                "name": "PassiveSegmentRef",
                "type": "Element",
            },
        )
