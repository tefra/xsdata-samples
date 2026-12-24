from __future__ import annotations

from dataclasses import dataclass

from cda.models.ii import Ii

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class Id(Ii):
    class Meta:
        name = "id"
        namespace = "urn:hl7-org:sdtc"
