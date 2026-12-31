from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.error_description_structure import ErrorDescriptionStructure
from siri.models.other_error import OtherError
from siri.models.unknown_subscription_error import UnknownSubscriptionError

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DataReceivedPayloadGroupErrorCondition:
    """
    :ivar unknown_subscription_error_or_other_error:
    :ivar description: Text description of error.
    """

    class Meta:
        global_type = False

    unknown_subscription_error_or_other_error: (
        UnknownSubscriptionError | OtherError
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "UnknownSubscriptionError",
                    "type": UnknownSubscriptionError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "OtherError",
                    "type": OtherError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        }
    )
    description: ErrorDescriptionStructure | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
