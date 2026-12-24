from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.radio_communication_channel_time_slice import (
    RadioCommunicationChannelTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadioCommunicationChannelTimeSlicePropertyType:
    radio_communication_channel_time_slice: RadioCommunicationChannelTimeSlice = field(
        metadata={
            "name": "RadioCommunicationChannelTimeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
