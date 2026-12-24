from __future__ import annotations

from dataclasses import dataclass

from cda.models.cs import Cs

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class StatusCode(Cs):
    class Meta:
        name = "statusCode"
        namespace = "urn:hl7-org:sdtc"
