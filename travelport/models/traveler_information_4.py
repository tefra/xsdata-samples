from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from travelport.models.phone_number_5 import PhoneNumber5

__NAMESPACE__ = "http://www.travelport.com/schema/common_v37_0"


@dataclass(kw_only=True)
class TravelerInformation4:
    """
    Traveler Information required for File Finishing.

    Parameters
    ----------
    emergency_contact
    home_airport
    visa_expiration_date
    booking_traveler_ref
        A reference to a passenger.
    """

    class Meta:
        name = "TravelerInformation"
        namespace = "http://www.travelport.com/schema/common_v37_0"

    emergency_contact: TravelerInformation4.EmergencyContact | None = field(
        default=None,
        metadata={
            "name": "EmergencyContact",
            "type": "Element",
        },
    )
    home_airport: str | None = field(
        default=None,
        metadata={
            "name": "HomeAirport",
            "type": "Attribute",
            "length": 3,
        },
    )
    visa_expiration_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "VisaExpirationDate",
            "type": "Attribute",
        },
    )
    booking_traveler_ref: str = field(
        metadata={
            "name": "BookingTravelerRef",
            "type": "Attribute",
        }
    )

    @dataclass(kw_only=True)
    class EmergencyContact:
        """
        Parameters
        ----------
        phone_number
        name
            Name of Emergency Contact Person
        relationship
            Relationship between Traveler and Emergency Contact Person
        """

        phone_number: PhoneNumber5 | None = field(
            default=None,
            metadata={
                "name": "PhoneNumber",
                "type": "Element",
            },
        )
        name: object | None = field(
            default=None,
            metadata={
                "name": "Name",
                "type": "Attribute",
            },
        )
        relationship: object | None = field(
            default=None,
            metadata={
                "name": "Relationship",
                "type": "Attribute",
            },
        )
