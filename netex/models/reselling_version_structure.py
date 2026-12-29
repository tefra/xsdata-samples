from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDuration

from .effective_from_enumeration import EffectiveFromEnumeration
from .empty_type_2 import EmptyType2
from .payment_method_enumeration import PaymentMethodEnumeration
from .per_basis_enumeration import PerBasisEnumeration
from .resell_type_enumeration import ResellTypeEnumeration
from .resell_when_enumeration import ResellWhenEnumeration
from .time_interval_ref_structure import TimeIntervalRefStructure
from .type_of_payment_method_refs_rel_structure import (
    TypeOfPaymentMethodRefsRelStructure,
)
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResellingVersionStructure(UsageParameterVersionStructure):
    """
    Type for RESELLING.

    Attributes:
        allowed: Whether ticket can be resold (ie refunded or exchanged
            respectively)
        can_change_class: Whether transaction to change class of ticket
            is allowed.
        unused_tickets_only: Whether only full tickets can be resold.
        only_at_certain_distribution_points: Whether reselling can only
            be done in certain places.
        resell_when: Event marking when there is resell status of the
            ticket changes.
        exchangable_from_any_time_or_exchangable_from_duration_or_exchangable_from_percent_use:
        exchangable_from_interval_ref: Reference to arbitrary
            TimeInterval determining period from which reselling can be
            done relative to trigger point.
        exchangable_until_any_time_or_exchangable_until_duration_or_exchangable_until_percent_use:
        exchangable_until_interval_ref: Reference to arbitrary
            TimeInterval determining period up until which reselling can
            be done relative to trigger point.
        effective_from: Constraint on when change can be made +v1.1
        notification_period: Notice period needed before transaction can
            be made. + v1.1
        has_fee: Whether these is a fee for a resale.
        refund_basis: Basis on which resale is made.
        payment_methods: PAYMENT METHODs allowed to pay fee or to make
            refund.
        types_of_payment_method_ref: Other PAYMENT METHODs allowed to
            pay fee or to make refund.
    """

    class Meta:
        name = "Reselling_VersionStructure"

    allowed: ResellTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "Allowed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    can_change_class: bool | None = field(
        default=None,
        metadata={
            "name": "CanChangeClass",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    unused_tickets_only: bool | None = field(
        default=None,
        metadata={
            "name": "UnusedTicketsOnly",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    only_at_certain_distribution_points: bool | None = field(
        default=None,
        metadata={
            "name": "OnlyAtCertainDistributionPoints",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    resell_when: ResellWhenEnumeration | None = field(
        default=None,
        metadata={
            "name": "ResellWhen",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    exchangable_from_any_time_or_exchangable_from_duration_or_exchangable_from_percent_use: (
        EmptyType2 | XmlDuration | Decimal | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ExchangableFromAnyTime",
                    "type": EmptyType2,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ExchangableFromDuration",
                    "type": XmlDuration,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ExchangableFromPercentUse",
                    "type": Decimal,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    exchangable_from_interval_ref: TimeIntervalRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExchangableFromIntervalRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    exchangable_until_any_time_or_exchangable_until_duration_or_exchangable_until_percent_use: (
        EmptyType2 | XmlDuration | Decimal | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ExchangableUntilAnyTime",
                    "type": EmptyType2,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ExchangableUntilDuration",
                    "type": XmlDuration,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ExchangableUntilPercentUse",
                    "type": Decimal,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    exchangable_until_interval_ref: TimeIntervalRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExchangableUntilIntervalRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    effective_from: EffectiveFromEnumeration | None = field(
        default=None,
        metadata={
            "name": "EffectiveFrom",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    notification_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "NotificationPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_fee: bool | None = field(
        default=None,
        metadata={
            "name": "HasFee",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    refund_basis: PerBasisEnumeration | None = field(
        default=None,
        metadata={
            "name": "RefundBasis",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    payment_methods: Sequence[PaymentMethodEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "PaymentMethods",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    types_of_payment_method_ref: TypeOfPaymentMethodRefsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "typesOfPaymentMethodRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
