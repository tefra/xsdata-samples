from __future__ import annotations

from dataclasses import dataclass

from siri.models.info_channel_discovery_request_structure import (
    InfoChannelDiscoveryRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InfoChannelRequest(InfoChannelDiscoveryRequestStructure):
    """
    Requests a list of the Info Channels covered by a Producer.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
