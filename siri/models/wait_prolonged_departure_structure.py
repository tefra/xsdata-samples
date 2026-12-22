from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_distributor_item_structure import (
    AbstractDistributorItemStructure,
)
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class WaitProlongedDepartureStructure(AbstractDistributorItemStructure):
    """
    Type for Distributor prolonged wait action.

    :ivar expected_departure_time: Estimated departure time from the
        connection.
    :ivar extensions:
    """

    expected_departure_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ExpectedDepartureTime",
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
