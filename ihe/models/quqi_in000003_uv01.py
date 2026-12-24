from __future__ import annotations

from dataclasses import dataclass

from ihe.models.quqi_in000003_uv01_type import QuqiIn000003Uv01Type

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class QuqiIn000003Uv01(QuqiIn000003Uv01Type):
    class Meta:
        name = "QUQI_IN000003UV01"
        namespace = "urn:hl7-org:v3"
