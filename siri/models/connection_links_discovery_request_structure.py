from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_discovery_request_structure import (
    AbstractDiscoveryRequestStructure,
)
from siri.models.bounding_box_structure import BoundingBoxStructure
from siri.models.connection_links_detail_enumeration import (
    ConnectionLinksDetailEnumeration,
)
from siri.models.extensions_1 import Extensions1
from siri.models.line_ref_structure import LineRefStructure
from siri.models.location_structure import LocationStructure
from siri.models.operator_ref_structure import OperatorRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionLinksDiscoveryRequestStructure(
    AbstractDiscoveryRequestStructure
):
    """
    Requests for CONNECTION LINK data for use in service requests. (since
    SIRI 2.0).

    :ivar bounding_box_or_circle_or_place_ref:
    :ivar line_ref: Filter the results to include only ConnectionLinks
        for stops associated with the specified line.
    :ivar operator_ref: Filter the results to include only Stop d run by
        the specified OPERATOR.
    :ivar language: Preferred languages in which to return text values.
        (since SIRI 2.0)
    :ivar connection_links_detail_level: Level of detail to include in
        response. Default is 'normal'. (since SIRI 2.0)
    :ivar extensions:
    :ivar version: Version number of request. Fixed
    """

    bounding_box_or_circle_or_place_ref: (
        BoundingBoxStructure | LocationStructure | str | None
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
            ),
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
    connection_links_detail_level: ConnectionLinksDetailEnumeration | None = (
        field(
            default=None,
            metadata={
                "name": "ConnectionLinksDetailLevel",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "normal",
            },
        )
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
        init=False,
        default="2.1",
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
