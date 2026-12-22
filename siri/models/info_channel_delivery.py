from __future__ import annotations

from dataclasses import dataclass

from siri.models.info_channel_delivery_structure import (
    InfoChannelDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InfoChannelDelivery(InfoChannelDeliveryStructure):
    """
    Returns the Info Channels covered by a service.

    Answers a InfoChannelRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
