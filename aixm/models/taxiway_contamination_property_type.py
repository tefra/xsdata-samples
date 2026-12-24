from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.taxiway_contamination import TaxiwayContamination

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiwayContaminationPropertyType(AbstractAixmpropertyType):
    taxiway_contamination: TaxiwayContamination | None = field(
        metadata={
            "name": "TaxiwayContamination",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
