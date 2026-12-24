from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.filter_type import FilterType
from ihe.models.registry_object_query_type import RegistryObjectQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class PersonQueryType(RegistryObjectQueryType):
    address_filter: list[FilterType] = field(
        default_factory=list,
        metadata={
            "name": "AddressFilter",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    person_name_filter: FilterType | None = field(
        default=None,
        metadata={
            "name": "PersonNameFilter",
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
