from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.payload_publication import PayloadPublication
from datexii.models.predefined_condition import PredefinedCondition

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class PredefinedConditionPublication(PayloadPublication):
    predefined_condition: list[PredefinedCondition] = field(
        default_factory=list,
        metadata={
            "name": "predefinedCondition",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_occurs": 1,
        },
    )
    predefined_condition_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_predefinedConditionPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
