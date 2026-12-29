from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_shared_user import CtSharedUser

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtUsers:
    class Meta:
        name = "CT_Users"

    user_info: list[CtSharedUser] = field(
        default_factory=list,
        metadata={
            "name": "userInfo",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "max_occurs": 256,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
