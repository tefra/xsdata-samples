from __future__ import annotations

from dataclasses import dataclass

from datexii.models.payload_publication import PayloadPublication

__NAMESPACE__ = "http://datex2.eu/schema/3/d2Payload"


@dataclass(kw_only=True)
class Payload(PayloadPublication):
    class Meta:
        name = "payload"
        namespace = "http://datex2.eu/schema/3/d2Payload"
