from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtWritingStyle:
    class Meta:
        name = "CT_WritingStyle"

    lang: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    vendor_id: str = field(
        metadata={
            "name": "vendorID",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    dll_version: str = field(
        metadata={
            "name": "dllVersion",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    nl_check: bool | StOnOff1 = field(
        default=StOnOff1.OFF,
        metadata={
            "name": "nlCheck",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    check_style: bool | StOnOff1 = field(
        metadata={
            "name": "checkStyle",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    app_name: str = field(
        metadata={
            "name": "appName",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
