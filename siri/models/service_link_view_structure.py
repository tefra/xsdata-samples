from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from siri.models.line_string import LineString
from siri.models.stop_point_ref_structure import StopPointRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceLinkViewStructure:
    """
    Simplified description of an update of a SERVICE LINK, in order to
    provide an updated schematic shape (not ROUTE POINTs) in case of
    rerouting.

    Only updated ServiceLink are expected to be provided here, the
    scheduled one being provided by a NeTEx feed. The SERVICE JOURNEY
    itself is knonw from the context.

    :ivar from_stop_point_ref: Reference to the SCHEDULED STOP POINT at
        which the related SERVICE LINK begins.
    :ivar to_stop_point_ref: Reference to the SCHEDULED STOP POINT at
        which the related SERVICE LINK ends.
    :ivar distance: Length of LINK.
    :ivar line_string: The shape (LineString) is mandatory in order to
        be consistent with the use case, which is to update the shape
    """

    from_stop_point_ref: StopPointRefStructure = field(
        metadata={
            "name": "FromStopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    to_stop_point_ref: StopPointRefStructure = field(
        metadata={
            "name": "ToStopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    distance: Decimal | None = field(
        default=None,
        metadata={
            "name": "Distance",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_string: LineString = field(
        metadata={
            "name": "LineString",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
