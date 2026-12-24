from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.measure_definition_versioned_reference import (
    MeasureDefinitionVersionedReference,
)
from datexii.models.predefined_action import PredefinedAction

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class PredefinedMeasureSelected:
    predefined_measure_reference: MeasureDefinitionVersionedReference = field(
        metadata={
            "name": "predefinedMeasureReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    predefined_action: list[PredefinedAction] = field(
        default_factory=list,
        metadata={
            "name": "predefinedAction",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    predefined_measure_selected_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_predefinedMeasureSelectedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
