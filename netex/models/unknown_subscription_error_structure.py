from __future__ import annotations

from dataclasses import dataclass, field

from .error_code_structure import ErrorCodeStructure
from .subscription_qualifier_structure import SubscriptionQualifierStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class UnknownSubscriptionErrorStructure(ErrorCodeStructure):
    """
    Type for Error: Subscription not found.

    Attributes:
        subscription_code: Ubscription code that could not be found. +
            SIRI v2.0
    """

    subscription_code: SubscriptionQualifierStructure | None = field(
        default=None,
        metadata={
            "name": "SubscriptionCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
