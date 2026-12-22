from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.activity import Activity
from siri.models.extension_type import ExtensionType
from siri.models.public_event_type_enum import PublicEventTypeEnum

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class PublicEvent(Activity):
    public_event_type: PublicEventTypeEnum = field(
        metadata={
            "name": "publicEventType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    public_event_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "publicEventExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
