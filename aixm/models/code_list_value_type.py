from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class CodeListValueType:
    class Meta:
        name = "CodeListValue_Type"

    value: str = field()
    code_list: str = field(
        metadata={
            "name": "codeList",
            "type": "Attribute",
        }
    )
    code_list_value: str = field(
        metadata={
            "name": "codeListValue",
            "type": "Attribute",
        }
    )
    code_space: str | None = field(
        default=None,
        metadata={
            "name": "codeSpace",
            "type": "Attribute",
        },
    )
