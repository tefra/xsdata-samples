from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.adxp_additional_locator import AdxpAdditionalLocator
from ihe.models.adxp_building_number_suffix import AdxpBuildingNumberSuffix
from ihe.models.adxp_care_of import AdxpCareOf
from ihe.models.adxp_census_tract import AdxpCensusTract
from ihe.models.adxp_city import AdxpCity
from ihe.models.adxp_country import AdxpCountry
from ihe.models.adxp_county import AdxpCounty
from ihe.models.adxp_delimiter import AdxpDelimiter
from ihe.models.adxp_delivery_address_line import AdxpDeliveryAddressLine
from ihe.models.adxp_delivery_installation_area import (
    AdxpDeliveryInstallationArea,
)
from ihe.models.adxp_delivery_installation_qualifier import (
    AdxpDeliveryInstallationQualifier,
)
from ihe.models.adxp_delivery_installation_type import (
    AdxpDeliveryInstallationType,
)
from ihe.models.adxp_delivery_mode import AdxpDeliveryMode
from ihe.models.adxp_delivery_mode_identifier import AdxpDeliveryModeIdentifier
from ihe.models.adxp_direction import AdxpDirection
from ihe.models.adxp_house_number import AdxpHouseNumber
from ihe.models.adxp_house_number_numeric import AdxpHouseNumberNumeric
from ihe.models.adxp_post_box import AdxpPostBox
from ihe.models.adxp_postal_code import AdxpPostalCode
from ihe.models.adxp_precinct import AdxpPrecinct
from ihe.models.adxp_state import AdxpState
from ihe.models.adxp_street_address_line import AdxpStreetAddressLine
from ihe.models.adxp_street_name import AdxpStreetName
from ihe.models.adxp_street_name_base import AdxpStreetNameBase
from ihe.models.adxp_street_name_type import AdxpStreetNameType
from ihe.models.adxp_unit_id import AdxpUnitId
from ihe.models.adxp_unit_type import AdxpUnitType
from ihe.models.any import AnyType
from ihe.models.postal_address_use import PostalAddressUse
from ihe.models.sxcm_ts import SxcmTs

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Ad(AnyType):
    """
    Mailing and home or office addresses.

    A sequence of address parts, such as street or post office Box, city,
    postal code, country, etc.

    Parameters
    ----------
    use
        A set of codes advising a system or user which address in a set of
        like addresses to select for a given purpose.
    is_not_ordered
        A boolean value specifying whether the order of the address parts is
        known or not. While the address parts are always a Sequence, the
        order in which they are presented may or may not be known. Where
        this matters, can be used to convey this information.
    content
    """

    class Meta:
        name = "AD"

    use: list[PostalAddressUse] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    is_not_ordered: str | None = field(
        default=None,
        metadata={
            "name": "isNotOrdered",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "delimiter",
                    "type": AdxpDelimiter,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "country",
                    "type": AdxpCountry,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "state",
                    "type": AdxpState,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "county",
                    "type": AdxpCounty,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "city",
                    "type": AdxpCity,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "postalCode",
                    "type": AdxpPostalCode,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "streetAddressLine",
                    "type": AdxpStreetAddressLine,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "houseNumber",
                    "type": AdxpHouseNumber,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "houseNumberNumeric",
                    "type": AdxpHouseNumberNumeric,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "direction",
                    "type": AdxpDirection,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "streetName",
                    "type": AdxpStreetName,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "streetNameBase",
                    "type": AdxpStreetNameBase,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "streetNameType",
                    "type": AdxpStreetNameType,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "additionalLocator",
                    "type": AdxpAdditionalLocator,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "unitID",
                    "type": AdxpUnitId,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "unitType",
                    "type": AdxpUnitType,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "careOf",
                    "type": AdxpCareOf,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "censusTract",
                    "type": AdxpCensusTract,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "deliveryAddressLine",
                    "type": AdxpDeliveryAddressLine,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "deliveryInstallationType",
                    "type": AdxpDeliveryInstallationType,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "deliveryInstallationArea",
                    "type": AdxpDeliveryInstallationArea,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "deliveryInstallationQualifier",
                    "type": AdxpDeliveryInstallationQualifier,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "deliveryMode",
                    "type": AdxpDeliveryMode,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "deliveryModeIdentifier",
                    "type": AdxpDeliveryModeIdentifier,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "buildingNumberSuffix",
                    "type": AdxpBuildingNumberSuffix,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "postBox",
                    "type": AdxpPostBox,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "precinct",
                    "type": AdxpPrecinct,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "useablePeriod",
                    "type": SxcmTs,
                    "namespace": "urn:hl7-org:v3",
                },
            ),
        },
    )
