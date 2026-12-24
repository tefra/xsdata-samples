from __future__ import annotations

from dataclasses import dataclass

from cda.models.in_fulfillment_of1_1 import InFulfillmentOf11

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class InFulfillmentOf1(InFulfillmentOf11):
    class Meta:
        name = "inFulfillmentOf1"
        namespace = "urn:hl7-org:sdtc"
