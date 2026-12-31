from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.error_description_structure import ErrorDescriptionStructure
from siri.models.other_error import OtherError
from siri.models.service_not_available_error import ServiceNotAvailableError

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CheckStatusPayloadGroupErrorCondition:
    """
    :ivar service_not_available_error_or_other_error:
    :ivar description: Text description of error.
    """

    class Meta:
        global_type = False

    service_not_available_error_or_other_error: (
        ServiceNotAvailableError | OtherError
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ServiceNotAvailableError",
                    "type": ServiceNotAvailableError,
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
