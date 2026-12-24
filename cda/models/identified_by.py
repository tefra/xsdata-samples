from __future__ import annotations

from dataclasses import dataclass

from cda.models.identified_by_1 import IdentifiedBy1

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class IdentifiedBy(IdentifiedBy1):
    class Meta:
        name = "identifiedBy"
        namespace = "urn:hl7-org:sdtc"
