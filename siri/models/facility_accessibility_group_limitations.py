from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.audible_signals_available import AudibleSignalsAvailable
from siri.models.escalator_free_access import EscalatorFreeAccess
from siri.models.lift_free_access import LiftFreeAccess
from siri.models.step_free_access import StepFreeAccess
from siri.models.visual_signs_available import VisualSignsAvailable
from siri.models.wheelchair_access import WheelchairAccess

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityAccessibilityGroupLimitations:
    """
    :ivar wheelchair_access:
    :ivar step_free_access:
    :ivar escalator_free_access:
    :ivar lift_free_access:
    :ivar audible_signals_available: Whether a PLACE / SITE ELEMENT has
        Audible signals for the visually impaired. Default is 'false'.
    :ivar visual_signs_available: Whether a PLACE / SITE ELEMENT has
        Visual signals for the hearing impaired. Default is 'unknown'.
    """

    class Meta:
        global_type = False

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
