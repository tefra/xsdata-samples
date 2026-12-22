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
    :ivar description: Text description of error.
    """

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
    description: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
