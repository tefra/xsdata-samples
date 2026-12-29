from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .other_debit_version_structure import OtherDebitVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OtherDebit(OtherDebitVersionStructure):
    """
    A LOG ENTRY recording data about a debiting action for a payment type
    other than a FARE PRODUCT SALE DEBIT, TRIP DEBIT, OFFENCE DEBIT or
    BOOKING DEBIT.

    Attributes:
        amount: PRICE amount. in specified currency.
        currency: Currency of Price ISO 4217.
        price_unit_ref:
        units: Other units for PRICE (If not in a currency).
        rule_step_results: Interim amounts for any pricing rules applied
            to derive price , for example VAT amount charged. +v1.1
        payment_method: Method of payment used.
        type_of_payment_method_ref:
        card_number: Card number used,
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
        id:
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    amount: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    currency: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    price_unit_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    units: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    rule_step_results: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    payment_method: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    type_of_payment_method_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    card_number: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
