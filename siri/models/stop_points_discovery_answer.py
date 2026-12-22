from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_structure import ExtensionsStructure
from siri.models.stop_points_delivery_structure import (
    StopPointsDeliveryStructure,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class StopPointsDiscoveryAnswer:
    class Meta:
        namespace = "http://wsdl.siri.org.uk"

    answer: StopPointsDeliveryStructure = field(
        metadata={
            "name": "Answer",
            "type": "Element",
            "namespace": "",
        }
    )
    answer_extension: ExtensionsStructure = field(
        metadata={
            "name": "AnswerExtension",
            "type": "Element",
            "namespace": "",
        }
    )
