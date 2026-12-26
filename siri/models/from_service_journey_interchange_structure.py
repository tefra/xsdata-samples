from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from siri.models.abstract_service_journey_interchange_structure import (
    AbstractServiceJourneyInterchangeStructure,
)
from siri.models.feeder_arrival_stop_ref import FeederArrivalStopRef
from siri.models.feeder_ref import FeederRef
from siri.models.interchange_code import InterchangeCode

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FromServiceJourneyInterchangeStructure(
    AbstractServiceJourneyInterchangeStructure
):
    """
    A planned SERVICE JOURNEY INTERCHANGE from a journey. (since SIRI 2.0).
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
    distributor_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    distributor_departure_stop_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    distributor_visit_number: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
