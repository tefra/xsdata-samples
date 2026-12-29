from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_ffcheck_box import CtFfcheckBox
from ooxml.models.ct_ffddlist import CtFfddlist
from ooxml.models.ct_ffhelp_text import CtFfhelpText
from ooxml.models.ct_ffname import CtFfname
from ooxml.models.ct_ffstatus_text import CtFfstatusText
from ooxml.models.ct_fftext_input import CtFftextInput
from ooxml.models.ct_macro_name import CtMacroName
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_unsigned_decimal_number import CtUnsignedDecimalNumber

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFfdata:
    class Meta:
        name = "CT_FFData"

    choice: list[
        CtFfname
        | CtDecimalNumber
        | CtUnsignedDecimalNumber
        | CtFfdata.Enabled
        | CtFfdata.CalcOnExit
        | CtFfdata.EntryMacro
        | CtFfdata.ExitMacro
        | CtFfhelpText
        | CtFfstatusText
        | CtFfcheckBox
        | CtFfddlist
        | CtFftextInput
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "name",
                    "type": CtFfname,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "label",
                    "type": CtDecimalNumber,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "tabIndex",
                    "type": CtUnsignedDecimalNumber,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "enabled",
                    "type": ForwardRef("CtFfdata.Enabled"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "calcOnExit",
                    "type": ForwardRef("CtFfdata.CalcOnExit"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "entryMacro",
                    "type": ForwardRef("CtFfdata.EntryMacro"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "exitMacro",
                    "type": ForwardRef("CtFfdata.ExitMacro"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "helpText",
                    "type": CtFfhelpText,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "statusText",
                    "type": CtFfstatusText,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "checkBox",
                    "type": CtFfcheckBox,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "ddList",
                    "type": CtFfddlist,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "textInput",
                    "type": CtFftextInput,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class Enabled(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class CalcOnExit(CtOnOff2):
        pass

    @dataclass(kw_only=True)
    class EntryMacro(CtMacroName):
        pass

    @dataclass(kw_only=True)
    class ExitMacro(CtMacroName):
        pass
