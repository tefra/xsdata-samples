from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.payment_address_1 import PaymentAddress1
from travelport.models.payment_phone_1 import PaymentPhone1
from travelport.models.type_date_options_1 import TypeDateOptions1
from travelport.models.type_key_element_1 import TypeKeyElement1
from travelport.models.type_payment_type_1 import TypePaymentType1

__NAMESPACE__ = "http://www.travelport.com/schema/sharedUprofile_v20_0"


@dataclass(kw_only=True)
class TypePaymentDetailsHistory1(TypeKeyElement1):
    """
    History Element for Payment Details.

    Parameters
    ----------
    payment_phone
        Payment Phone
    payment_address
        Payment Address
    start_date
        Payment start date
    expiration_date
        Payment expiration date
    type_value
        Type of Payment
    issued_to_name
        Name of the issuee
    extended_payment
        Extended Payment Indicator
    payment_supplier
        The supplier code of the payment. (VI, CA, AX, etc)
    account_number
        Payment account number. (ie. Credit card number, etc)
    description
        Description of the Payment
    priority_order
        Priority order associated with this PaymentDetails.
    owner_id
        Id of the profile who owns the Traveler's proprietary data.Should be
        the immediate parent id of the traveler.
    """

    class Meta:
        name = "typePaymentDetailsHistory"

    payment_phone: PaymentPhone1 | None = field(
        default=None,
        metadata={
            "name": "PaymentPhone",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/sharedUprofile_v20_0",
        },
    )
    payment_address: PaymentAddress1 | None = field(
        default=None,
        metadata={
            "name": "PaymentAddress",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/sharedUprofile_v20_0",
        },
    )
    start_date: TypeDateOptions1 | None = field(
        default=None,
        metadata={
            "name": "StartDate",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/sharedUprofile_v20_0",
        },
    )
    expiration_date: TypeDateOptions1 | None = field(
        default=None,
        metadata={
            "name": "ExpirationDate",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/sharedUprofile_v20_0",
        },
    )
    type_value: TypePaymentType1 | None = field(
        default=None,
        metadata={
            "name": "Type",
            "type": "Attribute",
        },
    )
    issued_to_name: str | None = field(
        default=None,
        metadata={
            "name": "IssuedToName",
            "type": "Attribute",
        },
    )
    extended_payment: bool | None = field(
        default=None,
        metadata={
            "name": "ExtendedPayment",
            "type": "Attribute",
        },
    )
    payment_supplier: str | None = field(
        default=None,
        metadata={
            "name": "PaymentSupplier",
            "type": "Attribute",
            "max_length": 6,
        },
    )
    account_number: str | None = field(
        default=None,
        metadata={
            "name": "AccountNumber",
            "type": "Attribute",
            "min_length": 1,
            "max_length": 255,
        },
    )
    description: str | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Attribute",
            "min_length": 1,
            "max_length": 255,
        },
    )
    priority_order: int | None = field(
        default=None,
        metadata={
            "name": "PriorityOrder",
            "type": "Attribute",
            "min_inclusive": 1,
            "max_inclusive": 99,
        },
    )
    owner_id: int | None = field(
        default=None,
        metadata={
            "name": "OwnerID",
            "type": "Attribute",
        },
    )
