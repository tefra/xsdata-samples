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
from siri.models.interchange_code import InterchangeCode

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ToServiceJourneyInterchangeStructure(
    AbstractServiceJourneyInterchangeStructure
):
    """
    A planned SERVICE JOURNEY INTERCHANGE to a journey. (since SIRI 2.0).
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
    extra_interchange_or_cancellation: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    reason_for_removal: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    feeder_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    feeder_arrival_stop_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    feeder_visit_number: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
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
