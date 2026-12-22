from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.data_managed_object_structure import (
    DataManagedObjectStructure,
)
from siri.models.equipment_type_ref_structure import EquipmentTypeRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class AbstractEquipmentStructure(DataManagedObjectStructure):
    """
    Type for abstract EQUIPMENT.

    :ivar equipment_id: Identifier of EQUIPMENT.
    :ivar equipment_name: Name of EQUIPMENT.
    :ivar type_of_equipment: Type for reference to TYPE OF EQUIPMENT.
    """

    equipment_id: str = field(
        metadata={
            "name": "EquipmentId",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        }
    )
    equipment_name: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "EquipmentName",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
    type_of_equipment: EquipmentTypeRefStructure | None = field(
        default=None,
        metadata={
            "name": "TypeOfEquipment",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
