from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.access_not_allowed_error import AccessNotAllowedError
from siri.models.allowed_resource_usage_exceeded_error import (
    AllowedResourceUsageExceededError,
)
from siri.models.beyond_data_horizon import BeyondDataHorizon
from siri.models.capability_not_supported_error import (
    CapabilityNotSupportedError,
)
from siri.models.invalid_data_references_error import (
    InvalidDataReferencesError,
)
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.no_info_for_topic_error import NoInfoForTopicError
from siri.models.other_error import OtherError
from siri.models.parameters_ignored_error import ParametersIgnoredError
from siri.models.service_not_available_error import ServiceNotAvailableError
from siri.models.unknown_extensions_error import UnknownExtensionsError

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ErrorConditionStructure:
    """
    Type for RequestErrorCondition.

    :ivar choice:
    :ivar description: Text description of error.
    """

    choice: (
        ServiceNotAvailableError
        | CapabilityNotSupportedError
        | AccessNotAllowedError
        | InvalidDataReferencesError
        | BeyondDataHorizon
        | NoInfoForTopicError
        | ParametersIgnoredError
        | UnknownExtensionsError
        | AllowedResourceUsageExceededError
        | OtherError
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
                    "name": "CapabilityNotSupportedError",
                    "type": CapabilityNotSupportedError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AccessNotAllowedError",
                    "type": AccessNotAllowedError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "InvalidDataReferencesError",
                    "type": InvalidDataReferencesError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "BeyondDataHorizon",
                    "type": BeyondDataHorizon,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "NoInfoForTopicError",
                    "type": NoInfoForTopicError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ParametersIgnoredError",
                    "type": ParametersIgnoredError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "UnknownExtensionsError",
                    "type": UnknownExtensionsError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AllowedResourceUsageExceededError",
                    "type": AllowedResourceUsageExceededError,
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
    description: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
