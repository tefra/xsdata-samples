from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StTltriggerEvent(StrEnum):
    ON_BEGIN = "onBegin"
    ON_END = "onEnd"
    BEGIN = "begin"
    END = "end"
    ON_CLICK = "onClick"
    ON_DBL_CLICK = "onDblClick"
    ON_MOUSE_OVER = "onMouseOver"
    ON_MOUSE_OUT = "onMouseOut"
    ON_NEXT = "onNext"
    ON_PREV = "onPrev"
    ON_STOP_AUDIO = "onStopAudio"
