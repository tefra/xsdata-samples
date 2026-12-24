from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.organisation_1 import Organisation1
from datexii.models.organisation_type_enum_3 import OrganisationTypeEnum3
from datexii.models.organisation_unit_1 import OrganisationUnit1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OrganisationSpecification(Organisation1):
    last_updated: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastUpdated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    name: MultilingualString = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    external_code: str | None = field(
        default=None,
        metadata={
            "name": "externalCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
        },
    )
    legal_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "legalName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    link_to_general_information: str | None = field(
        default=None,
        metadata={
            "name": "linkToGeneralInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    link_to_logo: str | None = field(
        default=None,
        metadata={
            "name": "linkToLogo",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    link_to_webform: str | None = field(
        default=None,
        metadata={
            "name": "linkToWebform",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    available24hours: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    responsibility: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    publishing_agreement: bool | None = field(
        default=None,
        metadata={
            "name": "publishingAgreement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    type_value: OrganisationTypeEnum3 | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    national_organisation_number: str | None = field(
        default=None,
        metadata={
            "name": "nationalOrganisationNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
        },
    )
    national_register: str | None = field(
        default=None,
        metadata={
            "name": "nationalRegister",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
        },
    )
    vat_identification_number: str | None = field(
        default=None,
        metadata={
            "name": "vatIdentificationNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
        },
    )
    organisation_unit: list[OrganisationUnit1] = field(
        default_factory=list,
        metadata={
            "name": "organisationUnit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "min_occurs": 1,
        },
    )
    sub_organisation: list[Organisation1] = field(
        default_factory=list,
        metadata={
            "name": "subOrganisation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    organisation_specification_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_organisationSpecificationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
