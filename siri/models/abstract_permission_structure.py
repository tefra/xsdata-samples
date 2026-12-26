from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.empty_type import EmptyType
from siri.models.participant_ref_structure import ParticipantRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AbstractPermissionStructure:
    """
    Type for Abstract Permission.

    :ivar all_participants_or_participant_ref:
    :ivar general_capabilities: Permissions for general capabilities.
    """

    all_participants_or_participant_ref: (
        EmptyType | ParticipantRefStructure
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AllParticipants",
                    "type": EmptyType,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ParticipantRef",
                    "type": ParticipantRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        }
    )
    general_capabilities: (
        AbstractPermissionStructure.GeneralCapabilities | None
    ) = field(
        default=None,
        metadata={
            "name": "GeneralCapabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class GeneralCapabilities:
        """
        :ivar request_response: Participant may make direct requests for
            data. Default is 'true'.
        :ivar publish_subscribe: Participant may create subscriptions.
            Default True.
        """

        request_response: bool = field(
            default=True,
            metadata={
                "name": "RequestResponse",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        publish_subscribe: bool = field(
            default=True,
            metadata={
                "name": "PublishSubscribe",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
