from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.suitability_enumeration import SuitabilityEnumeration
from siri.models.user_need_structure import UserNeedStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


@dataclass(kw_only=True)
class SuitabilityStructure:
    """
    Type for of a specific SUITABILITY.

    :ivar suitable: Whether the Facility is suitable.
    :ivar user_need: USER NEED for which SUITABILITY is specified.
    """

    suitable: SuitabilityEnumeration = field(
        metadata={
            "name": "Suitable",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        }
    )
    user_need: UserNeedStructure = field(
        metadata={
            "name": "UserNeed",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        }
    )
