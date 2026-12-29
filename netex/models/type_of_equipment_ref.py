from __future__ import annotations

from dataclasses import dataclass

from .type_of_equipment_ref_structure import TypeOfEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfEquipmentRef(TypeOfEquipmentRefStructure):
    """
    Reference to a TYPE OF EQUIPMENT.

    Some values are defined for EPIAP: "mobileRamp" for mobile Ramps,
    "permanentRamp" for permanent installation and "wheelchairLift" for a
    hoist.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
