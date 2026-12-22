from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_discovery_request_structure import (
    AbstractDiscoveryRequestStructure,
)
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceFeaturesDiscoveryRequestStructure(
    AbstractDiscoveryRequestStructure
):
    """
    Type for requests for TYPE OF PRODUCT CATEGORY reference data for use
    in service requests.

    :ivar extensions:
    :ivar version: Version number of request. Fixed
    """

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
