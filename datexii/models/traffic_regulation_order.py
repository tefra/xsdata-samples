from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.legal_basis import LegalBasis
from datexii.models.location_reference import LocationReference
from datexii.models.multilingual_string import MultilingualString
from datexii.models.reason_for_regulation_enum_2 import (
    ReasonForRegulationEnum2,
)
from datexii.models.traffic_regulation import TrafficRegulation
from datexii.models.traffic_regulation_order_status_enum_2 import (
    TrafficRegulationOrderStatusEnum2,
)
from datexii.models.validity import Validity

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TrafficRegulationOrder:
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    issuing_authority: MultilingualString = field(
        metadata={
            "name": "issuingAuthority",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    reason: list[ReasonForRegulationEnum2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    regulation_id: str = field(
        metadata={
            "name": "regulationId",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "max_length": 1024,
        }
    )
    status: TrafficRegulationOrderStatusEnum2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    implemented_validity: Validity | None = field(
        default=None,
        metadata={
            "name": "implementedValidity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    validity_by_order: Validity | None = field(
        default=None,
        metadata={
            "name": "validityByOrder",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    implemented_location: LocationReference | None = field(
        default=None,
        metadata={
            "name": "implementedLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    location_by_order: LocationReference | None = field(
        default=None,
        metadata={
            "name": "locationByOrder",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    traffic_regulation: list[TrafficRegulation] = field(
        default_factory=list,
        metadata={
            "name": "trafficRegulation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_occurs": 1,
        },
    )
    legal_basis: LegalBasis | None = field(
        default=None,
        metadata={
            "name": "legalBasis",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    traffic_regulation_order_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficRegulationOrderExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
