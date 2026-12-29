from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ffdata import CtFfdata
from ooxml.models.ct_text_2 import CtText2
from ooxml.models.ct_track_change_numbering import CtTrackChangeNumbering
from ooxml.models.st_fld_char_type import StFldCharType
from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFldChar:
    class Meta:
        name = "CT_FldChar"

    fld_data_or_ff_data_or_numbering_change: (
        CtText2 | CtFfdata | CtTrackChangeNumbering | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "fldData",
                    "type": CtText2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ffData",
                    "type": CtFfdata,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "numberingChange",
                    "type": CtTrackChangeNumbering,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
    fld_char_type: StFldCharType = field(
        metadata={
            "name": "fldCharType",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    fld_lock: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "fldLock",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    dirty: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
