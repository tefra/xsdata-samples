from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.animal_presence_type_enum_2 import AnimalPresenceTypeEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.obstruction import Obstruction

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class AnimalPresenceObstruction(Obstruction):
    alive: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    animal_presence_type: AnimalPresenceTypeEnum2 = field(
        metadata={
            "name": "animalPresenceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    animal_presence_obstruction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_animalPresenceObstructionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
