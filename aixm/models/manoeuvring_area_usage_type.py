from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_usage_condition_type import (
    AbstractUsageConditionType,
)
from aixm.models.code_operation_manoeuvring_area_type import (
    CodeOperationManoeuvringAreaType,
)
from aixm.models.code_usage_limitation_type import CodeUsageLimitationType
from aixm.models.condition_combination_type import (
    ConditionCombinationPropertyType,
)
from aixm.models.contact_information_property_type import (
    ContactInformationPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.val_duration_type import ValDurationType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ManoeuvringAreaUsageType(AbstractUsageConditionType):
    type_value: CodeUsageLimitationType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    prior_permission: ValDurationType | None = field(
        default=None,
        metadata={
            "name": "priorPermission",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    contact: list[ContactInformationPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    selection: ConditionCombinationPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    operation: CodeOperationManoeuvringAreaType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[ManoeuvringAreaUsageType.Extension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )
