from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.data_registration_events_type import (
    DataRegistrationEventsType,
)
from sdmx_ml.models.metadata_registration_events_type import (
    MetadataRegistrationEventsType,
)
from sdmx_ml.models.structural_repository_events_type import (
    StructuralRepositoryEventsType,
)

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/registry"


@dataclass(frozen=True, kw_only=True)
class EventSelectorType:
    """
    EventSelectorType describes the details of the events for a
    subscription.

    It allows subscribers to specify registry and repository events for
    which they wish to receive notifications.
    """

    structural_repository_events_or_data_registration_events_or_metadata_registration_events: tuple[
        StructuralRepositoryEventsType
        | DataRegistrationEventsType
        | MetadataRegistrationEventsType,
        ...,
    ] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "StructuralRepositoryEvents",
                    "type": StructuralRepositoryEventsType,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/registry",
                    "max_occurs": 3,
                },
                {
                    "name": "DataRegistrationEvents",
                    "type": DataRegistrationEventsType,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/registry",
                    "max_occurs": 3,
                },
                {
                    "name": "MetadataRegistrationEvents",
                    "type": MetadataRegistrationEventsType,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/registry",
                    "max_occurs": 3,
                },
            ),
            "min_occurs": 1,
            "max_occurs": 3,
        },
    )
