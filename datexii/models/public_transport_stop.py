from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.public_transport_schedule import PublicTransportSchedule
from datexii.models.related_location import RelatedLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class PublicTransportStop(RelatedLocation):
    public_transport_schedule: list[PublicTransportSchedule] = field(
        default_factory=list,
        metadata={
            "name": "publicTransportSchedule",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    public_transport_stop_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_publicTransportStopExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
