from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_identified_item_structure import (
    AbstractIdentifiedItemStructure,
)
from siri.models.delivery_variant_structure import DeliveryVariantStructure
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.extensions_1 import Extensions1
from siri.models.line_ref_structure import LineRefStructure
from siri.models.monitoring_ref_structure import MonitoringRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.situation_ref import SituationRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopLineNoticeStructure(AbstractIdentifiedItemStructure):
    """
    Type for a Stop Line Notice.

    :ivar monitoring_ref: Reference to a stop monitoring point to which
        LINE notice applies.
    :ivar line_ref: Reference to a LINE.
    :ivar direction_ref: Reference to a LINE DIRECTION DIRECTION,
        typically outward or return.
    :ivar published_line_name: Name or Number by which the LINE is known
        to the public. (since SIRI 2.0)
    :ivar line_note: Special text associated with LINE.
    :ivar delivery_variant: Variant of a notice for use in a particular
        media channel. (since SIRI 2.0)
    :ivar situation_ref:
    :ivar extensions:
    """

    monitoring_ref: MonitoringRefStructure = field(
        metadata={
            "name": "MonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    line_ref: LineRefStructure = field(
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    direction_ref: DirectionRefStructure = field(
        metadata={
            "name": "DirectionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    published_line_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "PublishedLineName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_note: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "LineNote",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    delivery_variant: list[DeliveryVariantStructure] = field(
        default_factory=list,
        metadata={
            "name": "DeliveryVariant",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_ref: list[SituationRef] = field(
        default_factory=list,
        metadata={
            "name": "SituationRef",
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
