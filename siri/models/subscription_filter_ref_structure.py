from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SubscriptionFilterRefStructure:
    """
    Type for unique identifier of Subscription filter within Participant.
    """

    value: str = field()
