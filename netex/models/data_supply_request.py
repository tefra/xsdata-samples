from __future__ import annotations

from dataclasses import dataclass

from .data_supply_request_structure import DataSupplyRequestStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DataSupplyRequest(DataSupplyRequestStructure):
    """
    Request from Consumer to Producer to fetch update previously notified
    by a Data ready message.

    Answered with a Service Delivery.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
