from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.reference_type import ReferenceType
from aixm.models.unit_definition_type import UnitDefinitionType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class BaseUnitType(UnitDefinitionType):
    units_system: ReferenceType = field(
        metadata={
            "name": "unitsSystem",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
