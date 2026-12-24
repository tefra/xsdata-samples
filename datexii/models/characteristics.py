from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.covered_enum_2 import CoveredEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.session_activation_mode_enum_2 import (
    SessionActivationModeEnum2,
)
from datexii.models.staff_enum_2 import StaffEnum2
from datexii.models.structure_grade_enum_2 import StructureGradeEnum2
from datexii.models.structure_type_enum_2 import StructureTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class Characteristics:
    activation_mode: list[SessionActivationModeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "activationMode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    structure_grade: StructureGradeEnum2 | None = field(
        default=None,
        metadata={
            "name": "structureGrade",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    robotic: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    access_controlled: bool | None = field(
        default=None,
        metadata={
            "name": "accessControlled",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    staffed: StaffEnum2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    structure_type: StructureTypeEnum2 = field(
        metadata={
            "name": "structureType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    covered_type: CoveredEnum2 | None = field(
        default=None,
        metadata={
            "name": "coveredType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    open_to_public: bool | None = field(
        default=None,
        metadata={
            "name": "openToPublic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    spaces_non_dedicated: int | None = field(
        default=None,
        metadata={
            "name": "spacesNonDedicated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    spaces_total: int | None = field(
        default=None,
        metadata={
            "name": "spacesTotal",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    access_for_persons_with_disabilities: list[bool] = field(
        default_factory=list,
        metadata={
            "name": "accessForPersonsWithDisabilities",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    characteristics_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_characteristicsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
