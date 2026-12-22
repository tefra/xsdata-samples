from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_links_delivery_structure import (
    ConnectionLinksDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionLinksDelivery(ConnectionLinksDeliveryStructure):
    """
    Returns the CONNECTION LINKs covered by a web service.

    Answers a LINEsRequest. (since SIRI 2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
