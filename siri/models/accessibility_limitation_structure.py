from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.audible_signals_available import AudibleSignalsAvailable
from siri.models.escalator_free_access import EscalatorFreeAccess
from siri.models.extensions_2 import Extensions2
from siri.models.lift_free_access import LiftFreeAccess
from siri.models.step_free_access import StepFreeAccess
from siri.models.validity_condition_structure import ValidityConditionStructure
from siri.models.visual_signs_available import VisualSignsAvailable
from siri.models.wheelchair_access import WheelchairAccess

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


@dataclass(kw_only=True)
class AccessibilityLimitationStructure:
    """
    Type for limitation on navigation.

    :ivar limitation_id: Identifier of LIMITATION.
    :ivar validity_condition: Validity condition governing applicability
        of LIMITATION.
    :ivar wheelchair_access:
    :ivar step_free_access:
    :ivar escalator_free_access:
    :ivar lift_free_access:
    :ivar audible_signals_available: Whether a PLACE / SITE ELEMENT has
        Audible signals for the visually impaired. Default is 'false'.
    :ivar visual_signs_available: Whether a PLACE / SITE ELEMENT has
        Visual signals for the hearing impaired. Default is 'unknown'.
    :ivar extensions:
    """

    limitation_id: str | None = field(
        default=None,
        metadata={
            "name": "LimitationId",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    validity_condition: ValidityConditionStructure | None = field(
        default=None,
        metadata={
            "name": "ValidityCondition",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    wheelchair_access: WheelchairAccess = field(
        metadata={
            "name": "WheelchairAccess",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        }
    )
    step_free_access: StepFreeAccess | None = field(
        default=None,
        metadata={
            "name": "StepFreeAccess",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    escalator_free_access: EscalatorFreeAccess | None = field(
        default=None,
        metadata={
            "name": "EscalatorFreeAccess",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    lift_free_access: LiftFreeAccess | None = field(
        default=None,
        metadata={
            "name": "LiftFreeAccess",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    audible_signals_available: AudibleSignalsAvailable | None = field(
        default=None,
        metadata={
            "name": "AudibleSignalsAvailable",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    visual_signs_available: VisualSignsAvailable | None = field(
        default=None,
        metadata={
            "name": "VisualSignsAvailable",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    extensions: Extensions2 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
