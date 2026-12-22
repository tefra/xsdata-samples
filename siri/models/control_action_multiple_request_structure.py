from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.control_action_filter_structure import (
    ControlActionFilterStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionMultipleRequestStructure(
    AbstractFunctionalServiceRequestStructure
):
    """
    Type for Functional Service Request for Control Action Service on
    multiple stops.

    :ivar control_action_filter: Request particulars for an individual
        stop as part of a list of multiple= requests.
    :ivar version:
    """

    control_action_filter: list[ControlActionFilterStructure] = field(
        default_factory=list,
        metadata={
            "name": "ControlActionFilter",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
