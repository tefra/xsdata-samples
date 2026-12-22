from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.parameterised_action_structure import (
    ParameterisedActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PublishToTvActionStructure(ParameterisedActionStructure):
    """
    Type for Notify SITUATION to TV channel.

    :ivar ceefax: Publish to Ceefax. Default is 'true'.
    :ivar teletext: Publish to Teletext. Default is 'true'.
    """

    ceefax: bool | None = field(
        default=None,
        metadata={
            "name": "Ceefax",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    teletext: bool | None = field(
        default=None,
        metadata={
            "name": "Teletext",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
