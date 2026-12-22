from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.context_structure import ContextStructure
from siri.models.extensions_1 import Extensions1
from siri.models.pt_situation_element_structure import (
    PtSituationElementStructure,
)
from siri.models.road_situation_element import RoadSituationElement

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangeDeliveryStructure(AbstractServiceDeliveryStructure):
    """
    Type for Delivery for Situation Exchange Service.

    Provides information about one or more vehicles; each has its own
    VEHICLE activity element.

    :ivar pt_situation_context: Default context for common properties of
        SITUATIONs, Values specified apply to all SITUATIONs unless
        overridden. Can be used optionally to reduce file bulk.
    :ivar situations: SITUATIONs in Delivery.
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    pt_situation_context: ContextStructure | None = field(
        default=None,
        metadata={
            "name": "PtSituationContext",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situations: SituationExchangeDeliveryStructure.Situations | None = field(
        default=None,
        metadata={
            "name": "Situations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class Situations:
        """
        :ivar pt_situation_element: Description of a SITUATION.
        :ivar road_situation_element:
        """

        pt_situation_element: list[PtSituationElementStructure] = field(
            default_factory=list,
            metadata={
                "name": "PtSituationElement",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        road_situation_element: list[RoadSituationElement] = field(
            default_factory=list,
            metadata={
                "name": "RoadSituationElement",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
