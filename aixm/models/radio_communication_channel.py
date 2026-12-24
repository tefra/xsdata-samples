from __future__ import annotations

from dataclasses import dataclass

from aixm.models.radio_communication_channel_type import (
    RadioCommunicationChannelType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadioCommunicationChannel(RadioCommunicationChannelType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
