from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.capability_access_control_structure import (
    CapabilityAccessControlStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageCapabilityAccessControlStructure(
    CapabilityAccessControlStructure
):
    """
    Type for access control.

    :ivar check_info_channel_ref: If access control is supported,
        whether access control by LINE is supported. Default is 'true'.
    """

    check_info_channel_ref: bool = field(
        default=True,
        metadata={
            "name": "CheckInfoChannelRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
