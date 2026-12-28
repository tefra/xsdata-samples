from __future__ import annotations

from dataclasses import dataclass, field

from sabre.models.action_code_type import ActionCodeType
from sabre.models.airport_information_type import AirportInformationType
from sabre.models.company_name_type import CompanyNameType
from sabre.models.equipment_type import EquipmentType
from sabre.models.operating_airline_type import OperatingAirlineType
from sabre.models.response_location_type import ResponseLocationType

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class BookFlightSegmentType:
    """
    Container for the flight segment data plus the MarriageGrp.

    Attributes:
        departure_airport: Departure point of flight segment.
        arrival_airport: Arrival point of flight segment.
        operating_airline: The operating airline of the flight if it is
            a codeshare  flight.
        equipment: The type of equipment  used for the  flight..
        marketing_airline: The marketing airline. This is required for
            use with scheduled airline messages but may be omitted for
            requests by tour operators.
        disclosure_airline: The disclosure airline. This is required by
            the DOT mandate.
        marriage_grp: Many airlines link connection flights together by
            terming them married segments.  When two or more segments
            are married, they must be processed as one unit. The
            segments must be moved, cancelled, and/or priced together.
            The value of the marriage group must be the same for all
            segments.
        stop_airports:
        departure_time_zone:
        arrival_time_zone:
        on_time_performance:
        tpa_extensions:
        departure_date_time:
        arrival_date_time:
        stop_quantity: The number of stops the flight makes
        rph:
        info_source:
        flight_number: The flight number of the flight. This is required
            for use with scheduled airline messages but may be omitted
            for requests by tour operators.
        tour_operator_flight_id: ID of a flight in the Tour Operator's
            inventory. This flight is not necessarily in the inventory
            of an airline. Rather, it is a code created by tour
            operators.
        res_book_desig_code: Specific Booking Class for this segment.
        action_code:
        number_in_party:
        elapsed_time: Elapsed segment trip time.
    """

    departure_airport: AirportInformationType = field(
        metadata={
            "name": "DepartureAirport",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        }
    )
    arrival_airport: AirportInformationType = field(
        metadata={
            "name": "ArrivalAirport",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        }
    )
    operating_airline: OperatingAirlineType | None = field(
        default=None,
        metadata={
            "name": "OperatingAirline",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    equipment: list[EquipmentType] = field(
        default_factory=list,
        metadata={
            "name": "Equipment",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
            "max_occurs": 2,
        },
    )
    marketing_airline: CompanyNameType | None = field(
        default=None,
        metadata={
            "name": "MarketingAirline",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    disclosure_airline: CompanyNameType | None = field(
        default=None,
        metadata={
            "name": "DisclosureAirline",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    marriage_grp: str | None = field(
        default=None,
        metadata={
            "name": "MarriageGrp",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
            "min_length": 1,
            "max_length": 16,
        },
    )
    stop_airports: BookFlightSegmentType.StopAirports | None = field(
        default=None,
        metadata={
            "name": "StopAirports",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    departure_time_zone: BookFlightSegmentType.DepartureTimeZone | None = (
        field(
            default=None,
            metadata={
                "name": "DepartureTimeZone",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
    )
    arrival_time_zone: BookFlightSegmentType.ArrivalTimeZone | None = field(
        default=None,
        metadata={
            "name": "ArrivalTimeZone",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    on_time_performance: BookFlightSegmentType.OnTimePerformance | None = (
        field(
            default=None,
            metadata={
                "name": "OnTimePerformance",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
    )
    tpa_extensions: BookFlightSegmentType.TpaExtensions | None = field(
        default=None,
        metadata={
            "name": "TPA_Extensions",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    departure_date_time: str = field(
        metadata={
            "name": "DepartureDateTime",
            "type": "Attribute",
        }
    )
    arrival_date_time: str | None = field(
        default=None,
        metadata={
            "name": "ArrivalDateTime",
            "type": "Attribute",
        },
    )
    stop_quantity: int | None = field(
        default=None,
        metadata={
            "name": "StopQuantity",
            "type": "Attribute",
        },
    )
    rph: str | None = field(
        default=None,
        metadata={
            "name": "RPH",
            "type": "Attribute",
            "pattern": r"^(?:[0-9]{1,8})$",
        },
    )
    info_source: str | None = field(
        default=None,
        metadata={
            "name": "InfoSource",
            "type": "Attribute",
            "min_length": 1,
            "max_length": 32,
        },
    )
    flight_number: str | None = field(
        default=None,
        metadata={
            "name": "FlightNumber",
            "type": "Attribute",
            "pattern": r"^(?:[0-9]{1,4}[A-Z]?)$",
        },
    )
    tour_operator_flight_id: str | None = field(
        default=None,
        metadata={
            "name": "TourOperatorFlightID",
            "type": "Attribute",
            "min_length": 1,
            "max_length": 8,
        },
    )
    res_book_desig_code: str | None = field(
        default=None,
        metadata={
            "name": "ResBookDesigCode",
            "type": "Attribute",
            "pattern": r"^(?:[A-Z\t\n\r ]{1,2})$",
        },
    )
    action_code: ActionCodeType | None = field(
        default=None,
        metadata={
            "name": "ActionCode",
            "type": "Attribute",
        },
    )
    number_in_party: int | None = field(
        default=None,
        metadata={
            "name": "NumberInParty",
            "type": "Attribute",
        },
    )
    elapsed_time: int | None = field(
        default=None,
        metadata={
            "name": "ElapsedTime",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class StopAirports:
        """
        Attributes:
            stop_airport: Stop point of flight segment.
        """

        stop_airport: list[BookFlightSegmentType.StopAirports.StopAirport] = (
            field(
                default_factory=list,
                metadata={
                    "name": "StopAirport",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                    "min_occurs": 1,
                },
            )
        )

        @dataclass(kw_only=True)
        class StopAirport(ResponseLocationType):
            """
            Attributes:
                arrival_date_time: This date should be of the form YYYY-
                    MM-DDTHH:MM:SS
                departure_date_time: This date should be of the form
                    YYYY-MM-DDTHH:MM:SS
                elapsed_time: Elapsed Time in minutes
                duration: Layover time in minutes
                gmtoffset:
                equipment: Equipment type
            """

            arrival_date_time: str | None = field(
                default=None,
                metadata={
                    "name": "ArrivalDateTime",
                    "type": "Attribute",
                },
            )
            departure_date_time: str | None = field(
                default=None,
                metadata={
                    "name": "DepartureDateTime",
                    "type": "Attribute",
                },
            )
            elapsed_time: int | None = field(
                default=None,
                metadata={
                    "name": "ElapsedTime",
                    "type": "Attribute",
                },
            )
            duration: int | None = field(
                default=None,
                metadata={
                    "name": "Duration",
                    "type": "Attribute",
                },
            )
            gmtoffset: float | None = field(
                default=None,
                metadata={
                    "name": "GMTOffset",
                    "type": "Attribute",
                },
            )
            equipment: object | None = field(
                default=None,
                metadata={
                    "name": "Equipment",
                    "type": "Attribute",
                },
            )

    @dataclass(kw_only=True)
    class DepartureTimeZone:
        gmtoffset: float | None = field(
            default=None,
            metadata={
                "name": "GMTOffset",
                "type": "Attribute",
            },
        )

    @dataclass(kw_only=True)
    class ArrivalTimeZone:
        gmtoffset: float | None = field(
            default=None,
            metadata={
                "name": "GMTOffset",
                "type": "Attribute",
            },
        )

    @dataclass(kw_only=True)
    class OnTimePerformance:
        level: str | None = field(
            default=None,
            metadata={
                "name": "Level",
                "type": "Attribute",
            },
        )
        percentage: str | None = field(
            default=None,
            metadata={
                "name": "Percentage",
                "type": "Attribute",
            },
        )

    @dataclass(kw_only=True)
    class TpaExtensions:
        e_ticket: BookFlightSegmentType.TpaExtensions.ETicket | None = field(
            default=None,
            metadata={
                "name": "eTicket",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        data_element: (
            BookFlightSegmentType.TpaExtensions.DataElement | None
        ) = field(
            default=None,
            metadata={
                "name": "DataElement",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        message: BookFlightSegmentType.TpaExtensions.Message | None = field(
            default=None,
            metadata={
                "name": "Message",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )

        @dataclass(kw_only=True)
        class ETicket:
            ind: bool | None = field(
                default=None,
                metadata={
                    "name": "Ind",
                    "type": "Attribute",
                },
            )

        @dataclass(kw_only=True)
        class DataElement:
            subject_to_government_approval: bool | None = field(
                default=None,
                metadata={
                    "name": "SubjectToGovernmentApproval",
                    "type": "Attribute",
                },
            )

        @dataclass(kw_only=True)
        class Message:
            type_value: str | None = field(
                default=None,
                metadata={
                    "name": "Type",
                    "type": "Attribute",
                },
            )
            text: str | None = field(
                default=None,
                metadata={
                    "name": "Text",
                    "type": "Attribute",
                },
            )
