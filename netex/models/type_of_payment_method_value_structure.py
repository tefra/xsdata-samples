from __future__ import annotations

from dataclasses import dataclass, field

from .payment_method_enumeration import PaymentMethodEnumeration
from .type_of_value_version_structure import TypeOfValueVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfPaymentMethodValueStructure(TypeOfValueVersionStructure):
    """
    Type for a TYPE OF TYPE OF PAYMENT METHOD.

    Attributes:
        payment_method: Payment method value.
        automated_use: Whether PAYMENT METHOD can be used for automated
            payments.
    """

    class Meta:
        name = "TypeOfPaymentMethod_ValueStructure"

    payment_method: PaymentMethodEnumeration | None = field(
        default=None,
        metadata={
            "name": "PaymentMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    automated_use: bool | None = field(
        default=None,
        metadata={
            "name": "AutomatedUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
