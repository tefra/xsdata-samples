from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.group_of_people_involved import GroupOfPeopleInvolved
from datexii.models.obstruction import Obstruction
from datexii.models.obstruction_type_enum_2 import ObstructionTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class GeneralObstruction(Obstruction):
    obstruction_type: list[ObstructionTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "obstructionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "min_occurs": 1,
        },
    )
    group_of_people_involved: list[GroupOfPeopleInvolved] = field(
        default_factory=list,
        metadata={
            "name": "groupOfPeopleInvolved",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    general_obstruction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_generalObstructionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
