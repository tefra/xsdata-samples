from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class LatencyConstraintTypeEnumSimple(StrEnum):
    """
    :cvar AGE: The [ARMetaClass{LatencyTimingConstraint}] is seen from
        the perspective of the
        [ARMetaClassRole{response}{TimingDescriptionEventChain}] event
        of the [ARMetaClassRole{scope}{LatencyTimingConstraint}]. Given
        a certain
        [ARMetaClassRole{response}{TimingDescriptionEventChain}] event,
        the age interval of the latest
        [ARMetaClassRole{stimulus}{TimingDescriptionEventChain}] is
        constrained.
    :cvar REACTION: The [ARMetaClass{LatencyTimingConstraint}] is seen
        from the perspective of the
        [ARMetaClassRole{stimulus}{TimingDescriptionEventChain}] event
        of the [ARMetaClassRole{scope}{LatencyTimingConstraint}]. Given
        a certain
        [ARMetaClassRole{stimulus}{TimingDescriptionEventChain}] event,
        the reaction interval of the first
        [ARMetaClassRole{response}{TimingDescriptionEventChain}] is
        constrained.
    """

    AGE = "AGE"
    REACTION = "REACTION"
