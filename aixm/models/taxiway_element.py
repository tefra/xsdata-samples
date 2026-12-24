from __future__ import annotations

from dataclasses import dataclass

from aixm.models.taxiway_element_type import TaxiwayElementType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiwayElement(TaxiwayElementType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
