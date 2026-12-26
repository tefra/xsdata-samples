from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from siri.models.abstract_service_journey_interchange_structure import (
    AbstractServiceJourneyInterchangeStructure,
)
from siri.models.distributor_departure_stop_ref import (
    DistributorDepartureStopRef,
)
from siri.models.distributor_ref import DistributorRef
from siri.models.feeder_arrival_stop_ref import FeederArrivalStopRef
from siri.models.feeder_ref import FeederRef
from siri.models.interchange_code import InterchangeCode

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceJourneyInterchangeStructure(
    AbstractServiceJourneyInterchangeStructure
):
    """
    A planned SERVICE JOURNEY INTERCHANGE between two journeys. (since SIRI
    2.0).
    """

    interchange_code_or_interchange_ref: InterchangeCode | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "InterchangeCode",
                    "type": InterchangeCode,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    reason_for_removal: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    feeder_ref: FeederRef = field(
        metadata={
            "name": "FeederRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    feeder_arrival_stop_ref: FeederArrivalStopRef = field(
        metadata={
            "name": "FeederArrivalStopRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    distributor_ref: DistributorRef = field(
        metadata={
            "name": "DistributorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    distributor_departure_stop_ref: DistributorDepartureStopRef = field(
        metadata={
            "name": "DistributorDepartureStopRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
