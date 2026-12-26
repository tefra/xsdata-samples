from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_discovery_request_structure import (
    AbstractDiscoveryRequestStructure,
)
from siri.models.bounding_box_structure import BoundingBoxStructure
from siri.models.extensions_1 import Extensions1
from siri.models.line_direction_structure import LineDirectionStructure
from siri.models.lines_detail_enumeration import LinesDetailEnumeration
from siri.models.location_structure import LocationStructure
from siri.models.operator_ref_structure import OperatorRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class LinesDiscoveryRequestStructure(AbstractDiscoveryRequestStructure):
    """
    Requests for LINE data for use in service requests.

    :ivar choice:
    :ivar operator_ref: Filter the results to include only Stop d run by
        the specified OPERATOR. (since SIRI 2.0)
    :ivar language: Preferred languages in which to return text values.
        (since SIRI 2.0)
    :ivar lines_detail_level: Level of detail to include in response.
        Default is 'normal'. (since SIRI 2.0)
    :ivar extensions:
    :ivar version: Version number of request. Fixed
    """

    choice: (
        BoundingBoxStructure
        | LocationStructure
        | str
        | LineDirectionStructure
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "BoundingBox",
                    "type": BoundingBoxStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Circle",
                    "type": LocationStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "PlaceRef",
                    "type": str,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "LineDirectionRef",
                    "type": LineDirectionStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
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
    language: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Language",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "en",
        },
    )
    lines_detail_level: LinesDetailEnumeration | None = field(
        default=None,
        metadata={
            "name": "LinesDetailLevel",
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
