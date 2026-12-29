from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StTltimeNodePresetClassType(StrEnum):
    ENTR = "entr"
    EXIT = "exit"
    EMPH = "emph"
    PATH = "path"
    VERB = "verb"
    MEDIACALL = "mediacall"
