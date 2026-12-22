from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.empty_type import EmptyType
from siri.models.participant_ref_structure import ParticipantRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AbstractPermissionStructure:
    """
    Type for Abstract Permission.

    :ivar all_participants: Parmissions apply by default to All
        participants. May be overridden by other separate permissions
        for individual.
    :ivar participant_ref: Permission applies to specified participant.
    :ivar general_capabilities: Permissions for general capabilities.
    """

    all_participants: EmptyType | None = field(
        default=None,
        metadata={
            "name": "AllParticipants",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    participant_ref: ParticipantRefStructure | None = field(
        default=None,
        metadata={
            "name": "ParticipantRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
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
