from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.external_identifier import ExternalIdentifier
from datexii.models.multilingual_string import MultilingualString
from datexii.models.organisation_2 import Organisation2
from datexii.models.organisation_type_enum_4 import OrganisationTypeEnum4
from datexii.models.organisation_unit_2 import OrganisationUnit2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class AnOrganisation(Organisation2):
    last_updated: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastUpdated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    name: MultilingualString = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    legal_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "legalName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    link_to_general_information: str | None = field(
        default=None,
        metadata={
            "name": "linkToGeneralInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    link_to_logo: str | None = field(
        default=None,
        metadata={
            "name": "linkToLogo",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    link_to_webform: str | None = field(
        default=None,
        metadata={
            "name": "linkToWebform",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    available24hours: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    responsibility: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    publishing_agreement: bool | None = field(
        default=None,
        metadata={
            "name": "publishingAgreement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    type_value: OrganisationTypeEnum4 | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    national_organisation_number: str | None = field(
        default=None,
        metadata={
            "name": "nationalOrganisationNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        },
    )
    national_register: str | None = field(
        default=None,
        metadata={
            "name": "nationalRegister",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        },
    )
    vat_identification_number: str | None = field(
        default=None,
        metadata={
            "name": "vatIdentificationNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        },
    )
    organisation_unit: list[OrganisationUnit2] = field(
        default_factory=list,
        metadata={
            "name": "organisationUnit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    external_identifier: list[ExternalIdentifier] = field(
        default_factory=list,
        metadata={
            "name": "externalIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    sub_organisation: list[Organisation2] = field(
        default_factory=list,
        metadata={
            "name": "subOrganisation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    an_organisation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_anOrganisationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
