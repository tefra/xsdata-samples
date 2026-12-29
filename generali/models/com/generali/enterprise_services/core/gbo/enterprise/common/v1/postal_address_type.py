from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.code_type import (
    CodeType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.idtype import (
    Idtype,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.text_type import (
    TextType,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1"
)


@dataclass(kw_only=True)
class PostalAddressType:
    """
    A definition of a postal address.
    """

    occupant_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "OccupantNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The occupant at this address",
        },
    )
    address_line1_text: TextType | None = field(
        default=None,
        metadata={
            "name": "AddressLine1Text",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The first line of the postal address",
        },
    )
    address_line2_text: TextType | None = field(
        default=None,
        metadata={
            "name": "AddressLine2Text",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The first line of the postal address",
        },
    )
    address_line3_text: TextType | None = field(
        default=None,
        metadata={
            "name": "AddressLine3Text",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The first line of the postal address",
        },
    )
    portal_door_text: TextType | None = field(
        default=None,
        metadata={
            "name": "PortalDoorText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The portal door number of the apartment or flat",
        },
    )
    portal_text: TextType | None = field(
        default=None,
        metadata={
            "name": "PortalText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The portal name of the apartment or flat",
        },
    )
    floor_number_text: TextType | None = field(
        default=None,
        metadata={
            "name": "FloorNumberText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The floor number within a building",
        },
    )
    floor_type: CodeType | None = field(
        default=None,
        metadata={
            "name": "FloorType",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": (
                "A description of the level within a building where numbers "
                "are not used"
            ),
        },
    )
    building_number_text: TextType | None = field(
        default=None,
        metadata={
            "name": "BuildingNumberText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": (
                "The building number expressed as text, for this address. e.g."
                " 38, 55a"
            ),
        },
    )
    building_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "BuildingNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The building name, expressed as text, of this address",
        },
    )
    street_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "StreetNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The street, expressed as text, of this address",
        },
    )
    street_suffix_text: TextType | None = field(
        default=None,
        metadata={
            "name": "StreetSuffixText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": (
                "A modifier to a street name often to denote a relative "
                "direction"
            ),
        },
    )
    street_type: CodeType | None = field(
        default=None,
        metadata={
            "name": "StreetType",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": (
                "The kind of thoroughfare. Example alley, avenue, boulevard, "
                "crescent etc"
            ),
        },
    )
    post_code_id: Idtype | None = field(
        default=None,
        metadata={
            "name": "PostCodeID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The PostCode or ZipCode of the postal address.",
        },
    )
    county_text: TextType | None = field(
        default=None,
        metadata={
            "name": "CountyText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": (
                "Name of the county in which the city falls, where applicable"
            ),
        },
    )
    country_code_id: CodeType | None = field(
        default=None,
        metadata={
            "name": "CountryCodeID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The ISO3166 country code for the address.",
        },
    )
    country_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "CountryNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The full name of the country.",
        },
    )
