from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.access_facility import AccessFacility

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MobilityDisruptionStructure:
    """
    Type for effect of EQUIPMENT availability change on impaired access
    users.

    :ivar mobility_impaired_access: Whether stop or service is
        accessible to mobility impaired users. This may be further
        qualified by one or more MobilityFacility instances to specify
        which types of mobility access are available (true) or not
        available (false). For example suitableForWheelChair, or
        stepFreeAccess.
    :ivar access_facility: Classification of Mobility Facility type -
        Based on Tpeg pti23.
    """

    mobility_impaired_access: bool = field(
        metadata={
            "name": "MobilityImpairedAccess",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    access_facility: list[AccessFacility] = field(
        default_factory=list,
        metadata={
            "name": "AccessFacility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
