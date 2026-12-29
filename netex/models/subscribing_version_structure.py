from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .payment_method_enumeration import PaymentMethodEnumeration
from .subscription_renewal_policy_enumeration import (
    SubscriptionRenewalPolicyEnumeration,
)
from .subscription_term_type_enumeration import SubscriptionTermTypeEnumeration
from .time_interval_refs_rel_structure import TimeIntervalRefsRelStructure
from .type_of_payment_method_refs_rel_structure import (
    TypeOfPaymentMethodRefsRelStructure,
)
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SubscribingVersionStructure(UsageParameterVersionStructure):
    """
    Type for SUBSCRIBING.

    Attributes:
        subscription_term_type: Type of subscription term, e.g. fixed,
            variable, etc.
        minimum_subscription_period: Minimum duration allowed for a
            subscription.
        maximum_subscription_period: Maximum duration allowed for a
            subscription.
        subscription_renewal_policy: Subscription renewal policy.
        possible_installmentt_intervals: Allowed billing Intervals for
            payment in installment.
        installment_payment_methods: Allowed means of payment of
            installations as standard value.
        installment_types_of_payment_method: Allowed means of payment of
            installations as TYPE OF PAYMENT METHOD.
    """

    class Meta:
        name = "Subscribing_VersionStructure"

    subscription_term_type: SubscriptionTermTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "SubscriptionTermType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "fixed",
        },
    )
    minimum_subscription_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumSubscriptionPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_subscription_period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumSubscriptionPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    subscription_renewal_policy: (
        SubscriptionRenewalPolicyEnumeration | None
    ) = field(
        default=None,
        metadata={
            "name": "SubscriptionRenewalPolicy",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "automatic",
        },
    )
    possible_installmentt_intervals: TimeIntervalRefsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "possibleInstallmenttIntervals",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    installment_payment_methods: Sequence[PaymentMethodEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "InstallmentPaymentMethods",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    installment_types_of_payment_method: (
        TypeOfPaymentMethodRefsRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "installmentTypesOfPaymentMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
