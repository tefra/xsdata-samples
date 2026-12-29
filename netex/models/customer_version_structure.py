from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDate, XmlDateTime

from .customer_accounts_rel_structure import CustomerAccountsRelStructure
from .customer_eligibilities_rel_structure import (
    CustomerEligibilitiesRelStructure,
)
from .entity_in_version_structure import DataManagedObjectStructure
from .fare_contracts_rel_structure import FareContractsRelStructure
from .gender_enumeration import GenderEnumeration
from .postal_address import PostalAddress
from .private_code_structure import PrivateCodeStructure
from .telephone_contact_structure import TelephoneContactStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerVersionStructure(DataManagedObjectStructure):
    """
    Type for CUSTOMER.

    Attributes:
        surname: Surname of CUSTOMER.
        first_name: First name of CUSTOMER.
        title: Title of CUSTOMER.
        date_of_birth: Date of birth of CUSTOMER.
        gender: Gender of CUSTOMER.
        height: Height of CUSTOMER.
        photo: Photo of CUSTOMER.
        smoker: Whether the customer likes to smoke. +1.2.2
        email: Email address of CUSTOMER. +v1.1
        email_verified: Email address of CUSTOMER last verified +v1.2.2
        phone: Phone number (usually personal mobile phone.
        phone_verified: Phone of CUSTOMER last verified. +v1.2.2
        postal_address:
        identity_document_ref: Identifier of Identity document of
            CUSTOMER.
        customer_eligibilities: Eligibilities for CUSTOMER.
        customer_accounts: CUSTOMER ACCOUNTs belonging to customer.
        fare_contracts: FARE CONTRACTs belonging to customer.
    """

    class Meta:
        name = "Customer_VersionStructure"

    surname: str | None = field(
        default=None,
        metadata={
            "name": "Surname",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    first_name: str | None = field(
        default=None,
        metadata={
            "name": "FirstName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "name": "Title",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    date_of_birth: XmlDate | None = field(
        default=None,
        metadata={
            "name": "DateOfBirth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    gender: GenderEnumeration | None = field(
        default=None,
        metadata={
            "name": "Gender",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    height: Decimal | None = field(
        default=None,
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    photo: str | None = field(
        default=None,
        metadata={
            "name": "Photo",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    smoker: bool | None = field(
        default=None,
        metadata={
            "name": "Smoker",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    email: str | None = field(
        default=None,
        metadata={
            "name": "Email",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    email_verified: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "EmailVerified",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    phone: TelephoneContactStructure | None = field(
        default=None,
        metadata={
            "name": "Phone",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    phone_verified: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "PhoneVerified",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    postal_address: PostalAddress | None = field(
        default=None,
        metadata={
            "name": "PostalAddress",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    identity_document_ref: PrivateCodeStructure | None = field(
        default=None,
        metadata={
            "name": "IdentityDocumentRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customer_eligibilities: CustomerEligibilitiesRelStructure | None = field(
        default=None,
        metadata={
            "name": "customerEligibilities",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customer_accounts: CustomerAccountsRelStructure | None = field(
        default=None,
        metadata={
            "name": "customerAccounts",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_contracts: FareContractsRelStructure | None = field(
        default=None,
        metadata={
            "name": "fareContracts",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
