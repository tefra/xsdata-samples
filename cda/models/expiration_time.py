from __future__ import annotations

from dataclasses import dataclass

from cda.models.ivl_ts import IvlTs

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class ExpirationTime(IvlTs):
    class Meta:
        name = "expirationTime"
        namespace = "urn:hl7-org:sdtc"
