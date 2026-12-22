from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.code_type import CodeType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CodeWithAuthorityType(CodeType):
    """
    gml:CodeWithAuthorityType requires that the codeSpace attribute is
    provided in an instance.
    """

    code_space: str = field(
        metadata={
            "name": "codeSpace",
            "type": "Attribute",
        }
    )
