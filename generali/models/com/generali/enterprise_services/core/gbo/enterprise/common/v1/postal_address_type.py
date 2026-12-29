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

    :ivar occupant_name_text: The occupant at this address
    :ivar address_line1_text: The first line of the postal address
    :ivar address_line2_text: The first line of the postal address
    :ivar address_line3_text: The first line of the postal address
    :ivar portal_door_text: The portal door number of the apartment or
        flat
    :ivar portal_text: The portal name of the apartment or flat
    :ivar floor_number_text: The floor number within a building
    :ivar floor_type: A description of the level within a building where
        numbers are not used
    :ivar building_number_text: The building number expressed as text,
        for this address. e.g. 38, 55a
    :ivar building_name_text: The building name, expressed as text, of
        this address
    :ivar street_name_text: The street, expressed as text, of this
        address
    :ivar street_suffix_text: A modifier to a street name often to
        denote a relative direction
    :ivar street_type: The kind of thoroughfare. Example alley, avenue,
        boulevard, crescent etc
    :ivar post_code_id: The PostCode or ZipCode of the postal address.
    :ivar county_text: Name of the county in which the city falls, where
        applicable
    :ivar country_code_id: The ISO3166 country code for the address.
    :ivar country_name_text: The full name of the country.
    """

    occupant_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "OccupantNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    address_line1_text: TextType | None = field(
        default=None,
        metadata={
            "name": "AddressLine1Text",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    address_line2_text: TextType | None = field(
        default=None,
        metadata={
            "name": "AddressLine2Text",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    address_line3_text: TextType | None = field(
        default=None,
        metadata={
            "name": "AddressLine3Text",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    portal_door_text: TextType | None = field(
        default=None,
        metadata={
            "name": "PortalDoorText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    portal_text: TextType | None = field(
        default=None,
        metadata={
            "name": "PortalText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    floor_number_text: TextType | None = field(
        default=None,
        metadata={
            "name": "FloorNumberText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    floor_type: CodeType | None = field(
        default=None,
        metadata={
            "name": "FloorType",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    building_number_text: TextType | None = field(
        default=None,
        metadata={
            "name": "BuildingNumberText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    building_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "BuildingNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    street_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "StreetNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    street_suffix_text: TextType | None = field(
        default=None,
        metadata={
            "name": "StreetSuffixText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    street_type: CodeType | None = field(
        default=None,
        metadata={
            "name": "StreetType",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    post_code_id: Idtype | None = field(
        default=None,
        metadata={
            "name": "PostCodeID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    county_text: TextType | None = field(
        default=None,
        metadata={
            "name": "CountyText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    country_code_id: CodeType | None = field(
        default=None,
        metadata={
            "name": "CountryCodeID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    country_name_text: TextType | None = field(
        default=None,
        metadata={
            "name": "CountryNameText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
