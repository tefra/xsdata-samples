from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.idtype import (
    Idtype,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.text_type import (
    TextType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_component_type import (
    BaseComponentType,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1"
)


@dataclass(kw_only=True)
class OrganisationActorType(BaseComponentType):
    """
    The definition of an Organisation parties basic details.
    """

    legal_name: TextType = field(
        metadata={
            "name": "LegalName",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "doc": "The legal name of the Organisation",
        }
    )
    gunsnumber: str = field(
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
        }
    )
    dunsnumber: str = field(
        metadata={
            "name": "DUNSNumber",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
            "length": 9,
            "pattern": r"^(?:([0-9]{9}))$",
            "doc": (
                "The D&B Universal Numbering System, abbreviated as DUNS, is "
                "the unique identifier assigned by D&B."
            ),
        }
    )
    national_id: Idtype = field(
        metadata={
            "name": "NationalId",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        }
    )
