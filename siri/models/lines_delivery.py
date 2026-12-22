from __future__ import annotations

from dataclasses import dataclass

from siri.models.lines_delivery_structure import LinesDeliveryStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class LinesDelivery(LinesDeliveryStructure):
    """
    Returns the LINEs covered by a web service.

    Answers a LINEsRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
