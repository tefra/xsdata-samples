from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_distributor_item_structure import (
    AbstractDistributorItemStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DistributorDepartureCancellationStructure(
    AbstractDistributorItemStructure
):
    """
    Type for Cancellation of a Distributor VEHICLE JOURNEY from a
    connection.

    :ivar reason: Reason for failure of connection. (Unbounded since
        SIRI 2.0)
    :ivar extensions:
    """

    reason: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "Reason",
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
