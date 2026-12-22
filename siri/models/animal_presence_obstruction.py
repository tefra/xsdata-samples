from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.animal_presence_type_enum import AnimalPresenceTypeEnum
from siri.models.extension_type import ExtensionType
from siri.models.obstruction import Obstruction

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class AnimalPresenceObstruction(Obstruction):
    alive: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    animal_presence_type: AnimalPresenceTypeEnum = field(
        metadata={
            "name": "animalPresenceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    animal_presence_obstruction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "animalPresenceObstructionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
