from __future__ import annotations

from dataclasses import dataclass, field

from .consumer_response_endpoint_structure import (
    ConsumerResponseEndpointStructure,
)
from .error_description_structure import ErrorDescriptionStructure
from .other_error import OtherError
from .status import Status
from .unknown_subscription_error import UnknownSubscriptionError

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DataReadyResponseStructure(ConsumerResponseEndpointStructure):
    """
    Type for Data ready Acknowledgement Response.

    Attributes:
        status:
        error_condition: Description of any error or warning condition
            as to why Consumer cannot fetch data.
    """

    status: Status | None = field(
        default=None,
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    error_condition: DataReadyResponseStructure.ErrorCondition | None = field(
        default=None,
        metadata={
            "name": "ErrorCondition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class ErrorCondition:
        """
        Attributes:
            unknown_subscription_error_or_other_error:
            description: Text description of error.
        """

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
