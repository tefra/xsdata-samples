from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.parameterised_action_structure import (
    ParameterisedActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PublishToDisplayActionStructure(ParameterisedActionStructure):
    """
    Type for Action Publish SITUATION To Display channel.

    :ivar on_place: Include in SITUATION lists on station displays.
    :ivar on_board: Include onboard displays.
    """

    on_place: bool | None = field(
        default=None,
        metadata={
            "name": "OnPlace",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    on_board: bool | None = field(
        default=None,
        metadata={
            "name": "OnBoard",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
