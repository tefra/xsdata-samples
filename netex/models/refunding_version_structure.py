from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .partial_refund_basis_enumeration import PartialRefundBasisEnumeration
from .payment_method_enumeration import PaymentMethodEnumeration
from .refund_policy_enumeration import RefundPolicyEnumeration
from .refund_type_enumeration import RefundTypeEnumeration
from .reselling_version_structure import ResellingVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RefundingVersionStructure(ResellingVersionStructure):
    """
    Type for REFUNDING.

    Attributes:
        refund_type: Type of Refund.
        refund_policy: Reasons for giving refunds. +v1.1
        partial_refund_basis: Basis on which partial refunds of period
            passes etc are calculated. +v1.1
        payment_method: DEPRECATED - use PaymentMethods on RESELLING
    """

    class Meta:
        name = "Refunding_VersionStructure"

    refund_type: RefundTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "RefundType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "unused",
        },
    )
    refund_policy: Sequence[RefundPolicyEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "RefundPolicy",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    partial_refund_basis: PartialRefundBasisEnumeration | None = field(
        default=None,
        metadata={
            "name": "PartialRefundBasis",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    payment_method: Sequence[PaymentMethodEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "PaymentMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
