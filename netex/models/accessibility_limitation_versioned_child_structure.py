from __future__ import annotations

from dataclasses import dataclass, field

from .audible_signals_available import AudibleSignalsAvailable
from .entity_in_version_structure import VersionedChildStructure
from .escalator_free_access import EscalatorFreeAccess
from .guide_dog_access import GuideDogAccess
from .level_access_into_vehicle import LevelAccessIntoVehicle
from .lift_free_access import LiftFreeAccess
from .ramp_free_access import RampFreeAccess
from .stair_free_access import StairFreeAccess
from .step_free_access import StepFreeAccess
from .tactile_guidance_available import TactileGuidanceAvailable
from .visual_signs_available import VisualSignsAvailable
from .wheelchair_access import WheelchairAccess

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessibilityLimitationVersionedChildStructure(VersionedChildStructure):
    """
    Type for an ACCESSIBILITY LIMITATION.

    Attributes:
        wheelchair_access:
        step_free_access:
        stair_free_access:
        escalator_free_access:
        lift_free_access:
        ramp_free_access:
        level_access_into_vehicle:
        audible_signals_available: Whether a PLACE has audible signals
            for the visually impaired.
        visual_signs_available: Whether a PLACE has visual signals for
            the hearing impaired.
        tactile_guidance_available: Whether a PLACE has tactile
            guidance.
        guide_dog_access: Whether a PLACE allows guide dog access.
    """

    class Meta:
        name = "AccessibilityLimitation_VersionedChildStructure"

    wheelchair_access: WheelchairAccess = field(
        metadata={
            "name": "WheelchairAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    step_free_access: StepFreeAccess | None = field(
        default=None,
        metadata={
            "name": "StepFreeAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    stair_free_access: StairFreeAccess | None = field(
        default=None,
        metadata={
            "name": "StairFreeAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    escalator_free_access: EscalatorFreeAccess | None = field(
        default=None,
        metadata={
            "name": "EscalatorFreeAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    lift_free_access: LiftFreeAccess | None = field(
        default=None,
        metadata={
            "name": "LiftFreeAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    ramp_free_access: RampFreeAccess | None = field(
        default=None,
        metadata={
            "name": "RampFreeAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    level_access_into_vehicle: LevelAccessIntoVehicle | None = field(
        default=None,
        metadata={
            "name": "LevelAccessIntoVehicle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    audible_signals_available: AudibleSignalsAvailable | None = field(
        default=None,
        metadata={
            "name": "AudibleSignalsAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    visual_signs_available: VisualSignsAvailable | None = field(
        default=None,
        metadata={
            "name": "VisualSignsAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tactile_guidance_available: TactileGuidanceAvailable | None = field(
        default=None,
        metadata={
            "name": "TactileGuidanceAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    guide_dog_access: GuideDogAccess | None = field(
        default=None,
        metadata={
            "name": "GuideDogAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
