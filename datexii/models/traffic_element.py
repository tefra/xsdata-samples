from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.situation_record import SituationRecord
from datexii.models.traffic_constriction_type_enum_2 import (
    TrafficConstrictionTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class TrafficElement(SituationRecord):
    traffic_constriction_type: TrafficConstrictionTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "trafficConstrictionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    traffic_element_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficElementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
