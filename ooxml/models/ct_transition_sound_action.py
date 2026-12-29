from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_empty_2 import CtEmpty2
from ooxml.models.ct_transition_start_sound_action import (
    CtTransitionStartSoundAction,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTransitionSoundAction:
    class Meta:
        name = "CT_TransitionSoundAction"

    st_snd_or_end_snd: CtTransitionStartSoundAction | CtEmpty2 = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "stSnd",
                    "type": CtTransitionStartSoundAction,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "endSnd",
                    "type": CtEmpty2,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        }
    )
