from __future__ import annotations

from dataclasses import dataclass, field

from .error_code_structure import ErrorCodeStructure
from .participant_ref_structure import ParticipantRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class UnknownSubscriberErrorStructure(ErrorCodeStructure):
    """
    Type for Error: Subscriber not found.

    Attributes:
        subscriber_ref: Id of subscriber that was not found + SIRI v2.0
    """

    subscriber_ref: ParticipantRefStructure | None = field(
        default=None,
        metadata={
            "name": "SubscriberRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
