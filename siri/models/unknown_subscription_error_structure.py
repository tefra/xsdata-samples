from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.error_code_structure import ErrorCodeStructure
from siri.models.subscription_qualifier_structure import (
    SubscriptionQualifierStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class UnknownSubscriptionErrorStructure(ErrorCodeStructure):
    """
    Type for Error: Subscription not found.

    :ivar subscription_code: Subscription code that could not be found.
        (since SIRI v2.0)
    """

    subscription_code: SubscriptionQualifierStructure | None = field(
        default=None,
        metadata={
            "name": "SubscriptionCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
