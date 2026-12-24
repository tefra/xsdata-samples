from __future__ import annotations

from dataclasses import dataclass

from cda.models.cd import Cd

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class Category(Cd):
    class Meta:
        name = "category"
        namespace = "urn:hl7-org:sdtc"
