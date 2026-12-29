from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_identified_component_type import (
    BaseIdentifiedComponentType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.checks_made_against_type import (
    ChecksMadeAgainstType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.checks_made_by_type import (
    ChecksMadeByType,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbo/common/v1"


@dataclass(kw_only=True)
class CheckType(BaseIdentifiedComponentType):
    """
    The schema containing the declarations for the framework check object.

    This is used to support the verification of a business object with a
    authoritative third-party reference, e.g. Dun and Bradstreet or a
    Postal Address lookup.
    """

    made_against: ChecksMadeAgainstType | None = field(
        default=None,
        metadata={
            "name": "MadeAgainst",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "The object against which the set of checks have been made."
            ),
        },
    )
    made_by: ChecksMadeByType | None = field(
        default=None,
        metadata={
            "name": "MadeBy",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "The person or organisation that made the checks against the "
                "business object."
            ),
        },
    )
