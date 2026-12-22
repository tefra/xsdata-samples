from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_links_discovery_request_structure import (
    ConnectionLinksDiscoveryRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionLinksRequest(ConnectionLinksDiscoveryRequestStructure):
    """
    Requests a list of the CONNECTION LINKs covered by a Producer. (since
    SIRI 2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
