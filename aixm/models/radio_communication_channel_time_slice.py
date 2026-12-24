from __future__ import annotations

from dataclasses import dataclass

from aixm.models.radio_communication_channel_time_slice_type import (
    RadioCommunicationChannelTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadioCommunicationChannelTimeSlice(
    RadioCommunicationChannelTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
