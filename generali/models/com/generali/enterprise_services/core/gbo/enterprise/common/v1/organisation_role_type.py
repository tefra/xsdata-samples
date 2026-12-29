from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.text_type import (
    TextType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_gboroles_type import (
    BaseGborolesType,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1"
)


@dataclass(kw_only=True)
class OrganisationRoleType(BaseGborolesType):
    legal_name: TextType | None = field(
        default=None,
        metadata={
            "name": "LegalName",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The legal name of the Organisation",
        },
    )
    gunsnumber: str | None = field(
        default=None,
        metadata={
            "name": "GUNSNumber",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "length": 10,
            "pattern": r"^(?:G([0-9]{9}))$",
            "doc": (
                "The Generali Universal Numbering System, abbreviated as GUNS,"
                " is the unique identifier assigned by Generali to a single "
                "business entity held in the Business Partner Repository "
                "(BPR)."
            ),
        },
    )
    dunsnumber: str | None = field(
        default=None,
        metadata={
            "name": "DUNSNumber",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "length": 9,
            "pattern": r"^(?:([0-9]{9}))$",
            "doc": (
                "The Generali Universal Numbering System, abbreviated as GUNS,"
                " is the unique identifier assigned by Generali to a single "
                "business entity held in the Business Partner Repository "
                "(BPR)."
            ),
        },
    )
