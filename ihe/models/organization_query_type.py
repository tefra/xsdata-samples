from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.filter_type import FilterType
from ihe.models.person_query_type import PersonQueryType
from ihe.models.registry_object_query_type import RegistryObjectQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class OrganizationQueryType(RegistryObjectQueryType):
    address_filter: list[FilterType] = field(
        default_factory=list,
        metadata={
            "name": "AddressFilter",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    telephone_number_filter: list[FilterType] = field(
        default_factory=list,
        metadata={
            "name": "TelephoneNumberFilter",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    email_address_filter: list[FilterType] = field(
        default_factory=list,
        metadata={
            "name": "EmailAddressFilter",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    parent_query: OrganizationQueryType | None = field(
        default=None,
        metadata={
            "name": "ParentQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    child_organization_query: list[OrganizationQueryType] = field(
        default_factory=list,
        metadata={
            "name": "ChildOrganizationQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    primary_contact_query: PersonQueryType | None = field(
        default=None,
        metadata={
            "name": "PrimaryContactQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
