from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from travelport.models.type_geo_political_area_type_1 import (
    TypeGeoPoliticalAreaType1,
)
from travelport.models.type_key_element_1 import TypeKeyElement1
from travelport.models.type_preference_purpose_1 import TypePreferencePurpose1

__NAMESPACE__ = "http://www.travelport.com/schema/sharedUprofile_v20_0"


@dataclass(kw_only=True)
class TypeBasePreferenceHistory1(TypeKeyElement1):
    """
    Base history element for the preference elements.

    Parameters
    ----------
    booking_start_date
    booking_end_date
    currency
    departure_geo_political_area_type
        Util: ReferenceDataRetrieveReq, TypeCodes  Airport, City Airport,
        City, Country, StateProvince and GeoPoliticalAreaType
    departure_geo_political_area_code
        Util: ReferenceDataRetrieveReq, TypeCodes  Airport, City Airport,
        City, Country, StateProvince and GeoPoliticalAreaType
    emphasis
    general_preference
    inclusive
        Indicates whether this preference is exclusive or inclusive (e.g.
        preference for not having a queen size bed vs preference to HAVE a
        queen size bed).
    loyalty_program_enrollment_ref
        A reference to a loyalty card element.
    other_loyalty_program_number
    payment_details_ref
        A reference to a payment details element list elsewhere.
    preference_payment_method
    purpose
        The purpose of the preference.
    priority_order
        Priority order associated with this Preference.
    supplier
    trip_approval
    """

    class Meta:
        name = "typeBasePreferenceHistory"

    booking_start_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "BookingStartDate",
            "type": "Attribute",
        },
    )
    booking_end_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "BookingEndDate",
            "type": "Attribute",
        },
    )
    currency: str | None = field(
        default=None,
        metadata={
            "name": "Currency",
            "type": "Attribute",
            "length": 3,
        },
    )
    departure_geo_political_area_type: TypeGeoPoliticalAreaType1 | None = (
        field(
            default=None,
            metadata={
                "name": "DepartureGeoPoliticalAreaType",
                "type": "Attribute",
            },
        )
    )
    departure_geo_political_area_code: str | None = field(
        default=None,
        metadata={
            "name": "DepartureGeoPoliticalAreaCode",
            "type": "Attribute",
            "max_length": 6,
        },
    )
    emphasis: bool | None = field(
        default=None,
        metadata={
            "name": "Emphasis",
            "type": "Attribute",
        },
    )
    general_preference: str | None = field(
        default=None,
        metadata={
            "name": "GeneralPreference",
            "type": "Attribute",
            "min_length": 1,
            "max_length": 255,
        },
    )
    inclusive: bool | None = field(
        default=None,
        metadata={
            "name": "Inclusive",
            "type": "Attribute",
        },
    )
    loyalty_program_enrollment_ref: str | None = field(
        default=None,
        metadata={
            "name": "LoyaltyProgramEnrollmentRef",
            "type": "Attribute",
        },
    )
    other_loyalty_program_number: str | None = field(
        default=None,
        metadata={
            "name": "OtherLoyaltyProgramNumber",
            "type": "Attribute",
            "max_length": 25,
        },
    )
    payment_details_ref: str | None = field(
        default=None,
        metadata={
            "name": "PaymentDetailsRef",
            "type": "Attribute",
        },
    )
    preference_payment_method: str | None = field(
        default=None,
        metadata={
            "name": "PreferencePaymentMethod",
            "type": "Attribute",
            "max_length": 6,
        },
    )
    purpose: TypePreferencePurpose1 | None = field(
        default=None,
        metadata={
            "name": "Purpose",
            "type": "Attribute",
        },
    )
    priority_order: int | None = field(
        default=None,
        metadata={
            "name": "PriorityOrder",
            "type": "Attribute",
            "min_inclusive": 1,
            "max_inclusive": 99,
        },
    )
    supplier: str | None = field(
        default=None,
        metadata={
            "name": "Supplier",
            "type": "Attribute",
            "max_length": 6,
        },
    )
    trip_approval: bool | None = field(
        default=None,
        metadata={
            "name": "TripApproval",
            "type": "Attribute",
        },
    )
