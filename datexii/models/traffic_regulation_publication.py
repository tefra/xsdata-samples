from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.ad_hoc_traffic_regulations import AdHocTrafficRegulations
from datexii.models.dynamic_traffic_regulations import (
    DynamicTrafficRegulations,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.payload_publication import PayloadPublication
from datexii.models.predefined_condition_publication_versioned_reference_1 import (
    PredefinedConditionPublicationVersionedReference1,
)
from datexii.models.traffic_regulations_by_authorised_actors import (
    TrafficRegulationsByAuthorisedActors,
)
from datexii.models.traffic_regulations_from_competent_authorities import (
    TrafficRegulationsFromCompetentAuthorities,
)
from datexii.models.traffic_regulations_without_traffic_regulation_order import (
    TrafficRegulationsWithoutTrafficRegulationOrder,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TrafficRegulationPublication(PayloadPublication):
    predefined_condition_publication_reference: list[
        PredefinedConditionPublicationVersionedReference1
    ] = field(
        default_factory=list,
        metadata={
            "name": "predefinedConditionPublicationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    traffic_regulations_from_competent_authorities: (
        TrafficRegulationsFromCompetentAuthorities | None
    ) = field(
        default=None,
        metadata={
            "name": "trafficRegulationsFromCompetentAuthorities",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    traffic_regulations_by_authorised_actors: (
        TrafficRegulationsByAuthorisedActors | None
    ) = field(
        default=None,
        metadata={
            "name": "trafficRegulationsByAuthorisedActors",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    ad_hoc_traffic_regulations: AdHocTrafficRegulations | None = field(
        default=None,
        metadata={
            "name": "adHocTrafficRegulations",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    dynamic_traffic_regulations: DynamicTrafficRegulations | None = field(
        default=None,
        metadata={
            "name": "dynamicTrafficRegulations",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    traffic_regulations_without_traffic_regulation_order: (
        TrafficRegulationsWithoutTrafficRegulationOrder | None
    ) = field(
        default=None,
        metadata={
            "name": "trafficRegulationsWithoutTrafficRegulationOrder",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    traffic_regulation_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficRegulationPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
