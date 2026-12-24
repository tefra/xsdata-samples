from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.measure import Measure
from datexii.models.measure_definition_versioned_reference import (
    MeasureDefinitionVersionedReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class MeasureByReference(Measure):
    measure_reference: MeasureDefinitionVersionedReference = field(
        metadata={
            "name": "measureReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    measure_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_measureByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
