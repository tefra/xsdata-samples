from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_pcnmethod_type import CodePcnmethodType
from aixm.models.code_pcnpavement_type import CodePcnpavementType
from aixm.models.code_pcnsubgrade_type import CodePcnsubgradeType
from aixm.models.code_pcntyre_pressure_type import CodePcntyrePressureType
from aixm.models.code_surface_composition_type import (
    CodeSurfaceCompositionType,
)
from aixm.models.code_surface_condition_type import CodeSurfaceConditionType
from aixm.models.code_surface_preparation_type import (
    CodeSurfacePreparationType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.val_lcntype import ValLcntype
from aixm.models.val_pcntype import ValPcntype
from aixm.models.val_pressure_type import ValPressureType
from aixm.models.val_weight_type import ValWeightType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SurfaceCharacteristicsType(AbstractAixmobjectType):
    composition: CodeSurfaceCompositionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    preparation: CodeSurfacePreparationType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    surface_condition: CodeSurfaceConditionType | None = field(
        default=None,
        metadata={
            "name": "surfaceCondition",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    class_pcn: ValPcntype | None = field(
        default=None,
        metadata={
            "name": "classPCN",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    pavement_type_pcn: CodePcnpavementType | None = field(
        default=None,
        metadata={
            "name": "pavementTypePCN",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    pavement_subgrade_pcn: CodePcnsubgradeType | None = field(
        default=None,
        metadata={
            "name": "pavementSubgradePCN",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    max_tyre_pressure_pcn: CodePcntyrePressureType | None = field(
        default=None,
        metadata={
            "name": "maxTyrePressurePCN",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    evaluation_method_pcn: CodePcnmethodType | None = field(
        default=None,
        metadata={
            "name": "evaluationMethodPCN",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    class_lcn: ValLcntype | None = field(
        default=None,
        metadata={
            "name": "classLCN",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    weight_siwl: ValWeightType | None = field(
        default=None,
        metadata={
            "name": "weightSIWL",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    tyre_pressure_siwl: ValPressureType | None = field(
        default=None,
        metadata={
            "name": "tyrePressureSIWL",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    weight_auw: ValWeightType | None = field(
        default=None,
        metadata={
            "name": "weightAUW",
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
    extension: list[SurfaceCharacteristicsType.Extension] = field(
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
