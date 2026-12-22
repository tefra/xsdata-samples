from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


class PyschosensoryNeedEnumeration(StrEnum):
    """
    Enumeration of specific psychosensory USER NEEDs.
    """

    VISUAL_IMPAIRMENT = "visualImpairment"
    AUDITORY_IMPAIRMENT = "auditoryImpairment"
    COGNITIVE_INPUT_IMPAIRMENT = "cognitiveInputImpairment"
    AVERSE_TO_LIFTS = "averseToLifts"
    AVERSE_TO_ESCALATORS = "averseToEscalators"
    AVERSE_TO_CONFINED_SPACES = "averseToConfinedSpaces"
    AVERSE_TO_CROWDS = "averseToCrowds"
    OTHER_PSYCHOSENSORY_NEED = "otherPsychosensoryNeed"
