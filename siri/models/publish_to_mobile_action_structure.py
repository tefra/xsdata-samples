from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.parameterised_action_structure import (
    ParameterisedActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PublishToMobileActionStructure(ParameterisedActionStructure):
    """
    Type for Action Publish SITUATION To Mobile Applications.

    :ivar incidents: Include in SITUATION lists on mobile site. Default
        is 'true'.
    :ivar home_page: Include in home page on mobile site. Default is
        'false'.
    """

    incidents: bool | None = field(
        default=None,
        metadata={
            "name": "Incidents",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    home_page: bool | None = field(
        default=None,
        metadata={
            "name": "HomePage",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
