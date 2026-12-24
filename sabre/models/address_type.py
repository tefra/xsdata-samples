from __future__ import annotations

from dataclasses import dataclass, field

from sabre.models.country_name_type import CountryNameType
from sabre.models.privacy_group_share_market_ind import (
    PrivacyGroupShareMarketInd,
)
from sabre.models.privacy_group_share_synch_ind import (
    PrivacyGroupShareSynchInd,
)
from sabre.models.state_prov_type import StateProvType
from sabre.models.street_nmbr_type import StreetNmbrType

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class AddressType:
    """
    Attributes:
        street_nmbr: Street Name and Number within the address
        bldg_room: Building name, room, apartment, or suite number.
        address_line:
        city_name: City name eg. Dublin
        postal_code: Post Office Code number.
        county: County Name eg. Fairfax
        state_prov: State name eg. Texas
        country_name: Country name eg. Ireland
        formatted_ind: Specifies if the associated data is formatted or
            not. If true, then it is formatted, if false, then not
            formatted.
        share_synch_ind:
        share_market_ind:
        type_value: Defines the type of address (e.g. home, business,
            other). Refer to OTA Code List Communication Location Type
            (CLT).
    """

    street_nmbr: StreetNmbrType | None = field(
        default=None,
        metadata={
            "name": "StreetNmbr",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    bldg_room: str | None = field(
        default=None,
        metadata={
            "name": "BldgRoom",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
            "min_length": 0,
            "max_length": 64,
        },
    )
    address_line: list[str] = field(
        default_factory=list,
        metadata={
            "name": "AddressLine",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
            "max_occurs": 5,
            "min_length": 1,
            "max_length": 64,
        },
    )
    city_name: str | None = field(
        default=None,
        metadata={
            "name": "CityName",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
            "min_length": 1,
            "max_length": 64,
        },
    )
    postal_code: str | None = field(
        default=None,
        metadata={
            "name": "PostalCode",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
            "min_length": 1,
            "max_length": 16,
        },
    )
    county: str | None = field(
        default=None,
        metadata={
            "name": "County",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
            "min_length": 1,
            "max_length": 32,
        },
    )
    state_prov: StateProvType | None = field(
        default=None,
        metadata={
            "name": "StateProv",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    country_name: CountryNameType | None = field(
        default=None,
        metadata={
            "name": "CountryName",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    formatted_ind: bool = field(
        default=False,
        metadata={
            "name": "FormattedInd",
            "type": "Attribute",
        },
    )
    share_synch_ind: PrivacyGroupShareSynchInd | None = field(
        default=None,
        metadata={
            "name": "ShareSynchInd",
            "type": "Attribute",
        },
    )
    share_market_ind: PrivacyGroupShareMarketInd | None = field(
        default=None,
        metadata={
            "name": "ShareMarketInd",
            "type": "Attribute",
        },
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "Type",
            "type": "Attribute",
        },
    )
