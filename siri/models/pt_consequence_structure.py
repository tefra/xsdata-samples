from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.affects_scope_structure import AffectsScopeStructure
from siri.models.blocking_structure import BlockingStructure
from siri.models.boarding_structure import BoardingStructure
from siri.models.casualties_structure import CasualtiesStructure
from siri.models.condition import Condition
from siri.models.delays_structure import DelaysStructure
from siri.models.easements_structure import EasementsStructure
from siri.models.extensions_1 import Extensions1
from siri.models.half_open_timestamp_output_range_structure import (
    HalfOpenTimestampOutputRangeStructure,
)
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.pt_advice_structure import PtAdviceStructure
from siri.models.service_link_views_structure import ServiceLinkViewsStructure
from siri.models.severity_enumeration import SeverityEnumeration
from siri.models.suitability_structure import SuitabilityStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PtConsequenceStructure:
    """
    Type for disruption.

    :ivar consequence_code: Unique identifier of the Consequence,
        facilitating its link with the ParametrisedActionStructure. The
        ConsequenceCode should remain unique during the lifecycle of the
        Situation and its subsequent elements. IMPORTANT NOTE: In SIRI
        v3.0, chances are high that the element will differ and/or be
        restructured though the functionality will not change.
    :ivar period: Period of effect of disruption, if different from that
        of SITUATION.
    :ivar condition: Structured classification(s) of effect on service,
        from which a standardized message can be generated.
    :ivar condition_name: Textual classification of effect on service,
        from which a standardized message can be generated. Not normally
        needed, except when Condition is absent.
    :ivar severity: Severity of disruption if different from that of
        SITUATION. TPEG pti26
    :ivar affects: Parts of transport network affected by disruption if
        different from that of SITUATION.
    :ivar suitabilities: Effect on different passenger needs.
    :ivar advice: Advice to passengers.
    :ivar blocking: How Disruption should be handled in Info systems.
    :ivar boarding: Change to normal boarding activity allowed at stop.
    :ivar delays: Information on delays.
    :ivar casualties: Information on casualties.
    :ivar easements: Description of fare exceptions allowed because of
        disruption.
    :ivar updated_service_links: List of SERVICE LINKs having updated
        shapes in that journey. This is only to provide updated the
        shapes of the journey (as gml:linestring), not to provide
        additional SERVICE LINK (provided through the sequence of CALLS)
    :ivar extensions:
    """

    consequence_code: str | None = field(
        default=None,
        metadata={
            "name": "ConsequenceCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    period: list[HalfOpenTimestampOutputRangeStructure] = field(
        default_factory=list,
        metadata={
            "name": "Period",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    condition: list[Condition] = field(
        default_factory=list,
        metadata={
            "name": "Condition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    condition_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "ConditionName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    severity: SeverityEnumeration | None = field(
        default=None,
        metadata={
            "name": "Severity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    affects: AffectsScopeStructure | None = field(
        default=None,
        metadata={
            "name": "Affects",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    suitabilities: PtConsequenceStructure.Suitabilities | None = field(
        default=None,
        metadata={
            "name": "Suitabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    advice: PtAdviceStructure | None = field(
        default=None,
        metadata={
            "name": "Advice",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    blocking: BlockingStructure | None = field(
        default=None,
        metadata={
            "name": "Blocking",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    boarding: BoardingStructure | None = field(
        default=None,
        metadata={
            "name": "Boarding",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    delays: DelaysStructure | None = field(
        default=None,
        metadata={
            "name": "Delays",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    casualties: CasualtiesStructure | None = field(
        default=None,
        metadata={
            "name": "Casualties",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    easements: list[EasementsStructure] = field(
        default_factory=list,
        metadata={
            "name": "Easements",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    updated_service_links: ServiceLinkViewsStructure | None = field(
        default=None,
        metadata={
            "name": "UpdatedServiceLinks",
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
    class Suitabilities:
        """
        :ivar suitability: Effect on a passenger need.
        """

        suitability: list[SuitabilityStructure] = field(
            default_factory=list,
            metadata={
                "name": "Suitability",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
