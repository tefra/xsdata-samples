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
from siri.models.endpoint_denied_access_error import EndpointDeniedAccessError
from siri.models.endpoint_not_available_access_error import (
    EndpointNotAvailableAccessError,
)
from siri.models.error_description_structure import ErrorDescriptionStructure
from siri.models.invalid_data_references_error import (
    InvalidDataReferencesError,
)
from siri.models.no_info_for_topic_error import NoInfoForTopicError
from siri.models.other_error import OtherError
from siri.models.parameters_ignored_error import ParametersIgnoredError
from siri.models.service_not_available_error import ServiceNotAvailableError
from siri.models.unapproved_key_access_error import UnapprovedKeyAccessError
from siri.models.unknown_endpoint_error import UnknownEndpointError
from siri.models.unknown_extensions_error import UnknownExtensionsError
from siri.models.unknown_participant_error import UnknownParticipantError
from siri.models.unknown_subscription_error import UnknownSubscriptionError

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ErrorConditionElementStructure:
    """
    Type for Standard ErrorConditions for Service request.

    :ivar choice:
    :ivar description: Text description of error.
    """

    choice: (
        UnapprovedKeyAccessError
        | UnknownParticipantError
        | UnknownEndpointError
        | EndpointDeniedAccessError
        | EndpointNotAvailableAccessError
        | ServiceNotAvailableError
        | CapabilityNotSupportedError
        | AccessNotAllowedError
        | InvalidDataReferencesError
        | BeyondDataHorizon
        | NoInfoForTopicError
        | ParametersIgnoredError
        | UnknownExtensionsError
        | AllowedResourceUsageExceededError
        | OtherError
        | UnknownSubscriptionError
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "UnapprovedKeyAccessError",
                    "type": UnapprovedKeyAccessError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "UnknownParticipantError",
                    "type": UnknownParticipantError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "UnknownEndpointError",
                    "type": UnknownEndpointError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "EndpointDeniedAccessError",
                    "type": EndpointDeniedAccessError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "EndpointNotAvailableAccessError",
                    "type": EndpointNotAvailableAccessError,
                    "namespace": "http://www.siri.org.uk/siri",
                },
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
                {
                    "name": "UnknownSubscriptionError",
                    "type": UnknownSubscriptionError,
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
