from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.control_action_ref import ControlActionRef
from siri.models.item_ref_structure import ItemRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionPayloadGroupRevokedControlActions:
    """
    :ivar revoked_control_action: Only certain Control Actions can be
        revoked. Revoking will typically only shorten the time scope of
        a Control Action.
    """

    class Meta:
        global_type = False

    revoked_control_action: list[
        ControlActionPayloadGroupRevokedControlActions.RevokedControlAction
    ] = field(
        default_factory=list,
        metadata={
            "name": "RevokedControlAction",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class RevokedControlAction:
        """
        :ivar control_action_ref_or_item_identifier_ref:
        :ivar revoked_from_date_time: Time at which the ControlAction
            has been revoke, or will be revoked.
        :ivar source_note: This is a note including a hint of who
            revoked this control action. It could include name and
            organisational unit of the information provider
        """

        control_action_ref_or_item_identifier_ref: (
            ControlActionRef | ItemRefStructure
        ) = field(
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "ControlActionRef",
                        "type": ControlActionRef,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "ItemIdentifierRef",
                        "type": ItemRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            }
        )
        revoked_from_date_time: XmlDateTime | None = field(
            default=None,
            metadata={
                "name": "RevokedFromDateTime",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        source_note: NaturalLanguageStringStructure | None = field(
            default=None,
            metadata={
                "name": "SourceNote",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
