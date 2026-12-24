from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.address import Address
from ihe.models.email_address import EmailAddress
from ihe.models.registry_object_type import RegistryObjectType
from ihe.models.telephone_number import TelephoneNumber

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class OrganizationType(RegistryObjectType):
    """
    Mapping of the same named interface in ebRIM.
    """

    address: list[Address] = field(
        default_factory=list,
        metadata={
            "name": "Address",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    telephone_number: list[TelephoneNumber] = field(
        default_factory=list,
        metadata={
            "name": "TelephoneNumber",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    email_address: list[EmailAddress] = field(
        default_factory=list,
        metadata={
            "name": "EmailAddress",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    parent: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    primary_contact: str | None = field(
        default=None,
        metadata={
            "name": "primaryContact",
            "type": "Attribute",
        },
    )
