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

    :ivar unapproved_key_access_error:
    :ivar unknown_participant_error: Error: Recipient for a message to
        be distributed is unknown. (since SIRI 2.0)
    :ivar unknown_endpoint_error:
    :ivar endpoint_denied_access_error:
    :ivar endpoint_not_available_access_error:
    :ivar service_not_available_error:
    :ivar capability_not_supported_error:
    :ivar access_not_allowed_error:
    :ivar invalid_data_references_error:
    :ivar beyond_data_horizon: Error: Data period or subscription period
        is outside of period covered by service. (since SIRI 2.0).
    :ivar no_info_for_topic_error:
    :ivar parameters_ignored_error:
    :ivar unknown_extensions_error: Error: Request contained extensions
        that were not supported by the producer. A response has been
        provided but some or all extensions have been ignored. (since
        SIRI 2.0).
    :ivar allowed_resource_usage_exceeded_error:
    :ivar other_error:
    :ivar unknown_subscription_error:
    :ivar description: Text description of error.
    """

    unapproved_key_access_error: UnapprovedKeyAccessError | None = field(
        default=None,
        metadata={
            "name": "UnapprovedKeyAccessError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    unknown_participant_error: UnknownParticipantError | None = field(
        default=None,
        metadata={
            "name": "UnknownParticipantError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    unknown_endpoint_error: UnknownEndpointError | None = field(
        default=None,
        metadata={
            "name": "UnknownEndpointError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    endpoint_denied_access_error: EndpointDeniedAccessError | None = field(
        default=None,
        metadata={
            "name": "EndpointDeniedAccessError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    endpoint_not_available_access_error: (
        EndpointNotAvailableAccessError | None
    ) = field(
        default=None,
        metadata={
            "name": "EndpointNotAvailableAccessError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    service_not_available_error: ServiceNotAvailableError | None = field(
        default=None,
        metadata={
            "name": "ServiceNotAvailableError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    capability_not_supported_error: CapabilityNotSupportedError | None = field(
        default=None,
        metadata={
            "name": "CapabilityNotSupportedError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    access_not_allowed_error: AccessNotAllowedError | None = field(
        default=None,
        metadata={
            "name": "AccessNotAllowedError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    invalid_data_references_error: InvalidDataReferencesError | None = field(
        default=None,
        metadata={
            "name": "InvalidDataReferencesError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    beyond_data_horizon: BeyondDataHorizon | None = field(
        default=None,
        metadata={
            "name": "BeyondDataHorizon",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    no_info_for_topic_error: NoInfoForTopicError | None = field(
        default=None,
        metadata={
            "name": "NoInfoForTopicError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    parameters_ignored_error: ParametersIgnoredError | None = field(
        default=None,
        metadata={
            "name": "ParametersIgnoredError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    unknown_extensions_error: UnknownExtensionsError | None = field(
        default=None,
        metadata={
            "name": "UnknownExtensionsError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    allowed_resource_usage_exceeded_error: (
        AllowedResourceUsageExceededError | None
    ) = field(
        default=None,
        metadata={
            "name": "AllowedResourceUsageExceededError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    other_error: OtherError | None = field(
        default=None,
        metadata={
            "name": "OtherError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    unknown_subscription_error: UnknownSubscriptionError | None = field(
        default=None,
        metadata={
            "name": "UnknownSubscriptionError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    description: ErrorDescriptionStructure | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
