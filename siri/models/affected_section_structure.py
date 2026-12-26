from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from siri.models.extensions_1 import Extensions1
from siri.models.link_projection_structure import LinkProjectionStructure
from siri.models.offset_structure import OffsetStructure
from siri.models.quay_ref_structure_2 import QuayRefStructure2
from siri.models.section_ref_structure import SectionRefStructure
from siri.models.stop_place_ref_structure import StopPlaceRefStructure
from siri.models.stop_point_ref_structure import StopPointRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedSectionStructure:
    """
    Type for information about the SECTIONs affected by a SITUATION.

    :ivar section_ref_or_indirect_section_ref:
    :ivar link_projection: GIs projection of Section. NB Line here means
        Geometry Polyline, not Transmodel Transport Line.
    :ivar offset: Offset from start or end of section to use when
        projecting.
    :ivar extensions:
    """

    section_ref_or_indirect_section_ref: (
        SectionRefStructure
        | AffectedSectionStructure.IndirectSectionRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SectionRef",
                    "type": SectionRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "IndirectSectionRef",
                    "type": ForwardRef(
                        "AffectedSectionStructure.IndirectSectionRef"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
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

    @dataclass(kw_only=True)
    class IndirectSectionRef:
        first_stop_point_ref_or_first_stop_place_ref_or_first_quay_ref: (
            StopPointRefStructure | StopPlaceRefStructure | QuayRefStructure2
        ) = field(
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "FirstStopPointRef",
                        "type": StopPointRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "FirstStopPlaceRef",
                        "type": StopPlaceRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "FirstQuayRef",
                        "type": QuayRefStructure2,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            }
        )
        intermediate_stop_point_ref_or_intermediate_stop_place_ref_or_intermediate_quay_ref: list[
            StopPointRefStructure | StopPlaceRefStructure | QuayRefStructure2
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "IntermediateStopPointRef",
                        "type": StopPointRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "IntermediateStopPlaceRef",
                        "type": StopPlaceRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "IntermediateQuayRef",
                        "type": QuayRefStructure2,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            },
        )
        last_stop_point_ref_or_last_stop_place_ref_or_last_quay_ref: (
            StopPointRefStructure | StopPlaceRefStructure | QuayRefStructure2
        ) = field(
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "LastStopPointRef",
                        "type": StopPointRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "LastStopPlaceRef",
                        "type": StopPlaceRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "LastQuayRef",
                        "type": QuayRefStructure2,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            }
        )
