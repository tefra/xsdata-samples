from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.capability_not_supported_error import (
    CapabilityNotSupportedError,
)
from siri.models.error_description_structure import ErrorDescriptionStructure
from siri.models.other_error import OtherError

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceDeliveryRequestStatusGroupErrorCondition:
    """
    :ivar capability_not_supported_error_or_other_error:
    :ivar description: Text description of error.
    """

    class Meta:
        global_type = False

    capability_not_supported_error_or_other_error: (
        CapabilityNotSupportedError | OtherError
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CapabilityNotSupportedError",
                    "type": CapabilityNotSupportedError,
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
