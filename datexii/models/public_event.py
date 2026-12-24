from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activity import Activity
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.public_event_type_enum_2 import PublicEventTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class PublicEvent(Activity):
    public_event_type: PublicEventTypeEnum2 = field(
        metadata={
            "name": "publicEventType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    venue_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "venueName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    public_event_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_publicEventExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
