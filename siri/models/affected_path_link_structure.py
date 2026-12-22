from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.accessibility_feature_enumeration_2 import (
    AccessibilityFeatureEnumeration2,
)
from siri.models.extensions_1 import Extensions1
from siri.models.link_projection_structure import LinkProjectionStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.offset_structure import OffsetStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedPathLinkStructure:
    """
    Information about a CONNECTION link from a given stop affected by a
    SITUATION.

    :ivar link_ref: Identifier of CONNECTION link.
    :ivar link_name: Description of Link. (Unbounded since SIRI 2.0)
    :ivar accessibility_feature: Nature of CONNECTION link.
    :ivar link_direction: Description of a DIRECTION of CONNECTION link.
    :ivar link_projection: GIs projection of Section. NB Line here means
        Geometry Polyline, not Transmodel Transport Line.
    :ivar offset: Offset from start or end of section to use when
        projecting.
    :ivar extensions:
    """

    link_ref: list[str] = field(
        default_factory=list,
        metadata={
            "name": "LinkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    link_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "LinkName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    accessibility_feature: AccessibilityFeatureEnumeration2 | None = field(
        default=None,
        metadata={
            "name": "AccessibilityFeature",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    link_direction: list[str] = field(
        default_factory=list,
        metadata={
            "name": "LinkDirection",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    link_projection: LinkProjectionStructure | None = field(
        default=None,
        metadata={
            "name": "LinkProjection",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    offset: OffsetStructure | None = field(
        default=None,
        metadata={
            "name": "Offset",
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
