from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_discovery_request_structure import (
    AbstractDiscoveryRequestStructure,
)
from siri.models.bounding_box_structure import BoundingBoxStructure
from siri.models.extensions_1 import Extensions1
from siri.models.facility_detail_enumeration import FacilityDetailEnumeration
from siri.models.line_ref_structure import LineRefStructure
from siri.models.operator_ref_structure import OperatorRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityRequestStructure(AbstractDiscoveryRequestStructure):
    """
    Requests for info channels for use in service requests.

    :ivar bounding_box: Rectangle containing Facilities be returned.
        (since SIRI 2.0)
    :ivar place_ref: Filter the results to include only Facilities
        associated with the TOPOGRAPHIC PLACE. (since SIRI 2.0)
    :ivar operator_ref: Filter the results to include only Facilities
        run by the specified OPERATOR. (since SIRI 2.0)
    :ivar line_ref: Filter the results to include only Facilities for
        the given LINE. (since SIRI 2.0)
    :ivar language: Preferred languages in which to return text values.
        (since SIRI 2.0)
    :ivar facility_detail_level: Level of detail to include in response.
        Default is 'normal'. (since SIRI 2.0)
    :ivar extensions:
    :ivar version: Version number of request. Fixed
    """

    bounding_box: BoundingBoxStructure | None = field(
        default=None,
        metadata={
            "name": "BoundingBox",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    place_ref: str | None = field(
        default=None,
        metadata={
            "name": "PlaceRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operator_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_ref: LineRefStructure | None = field(
        default=None,
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    language: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Language",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "en",
        },
    )
    facility_detail_level: FacilityDetailEnumeration | None = field(
        default=None,
        metadata={
            "name": "FacilityDetailLevel",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "normal",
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
