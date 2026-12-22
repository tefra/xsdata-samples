from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.control_action_code import ControlActionCode
from siri.models.control_action_version import ControlActionVersion
from siri.models.item_ref_structure import ItemRefStructure
from siri.models.participant_ref_structure import ParticipantRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AbstractControlActionHeaderStructure:
    """
    Type for abstract CONTROL ACTION Header.

    :ivar item_identifier: Unique identifier of Item within data horizon
        of producer. Can be used to refer to the Item later for server
        side cleardown.
    :ivar creation_time: Time of creation of CONTROL ACTION
    :ivar group_of_control_action_ref: Reference to a set of related
        ControlAction items. By specifying this element here, this
        Control Action is added to that group. Note that, in parallel,
        there are also other mechanisms to group and un-group Control
        Actions.
    :ivar participant_ref: Unique identifier of a Participant. Provides
        namespace for CONTROL ACTION If absent provided from context.
    :ivar control_action_code: Unique identifier of CONTROL ACTION
        within a Participant. Excludes any version number.
    :ivar version: Unique identifier of update version within a CONTROL
        ACTION Number Omit if reference to the base CONTROL ACTION
    :ivar versioned_at_time: Time at which CONTROL ACTION element was
        versioned. Once versioned, no further changes can be made.
    """

    item_identifier: str | None = field(
        default=None,
        metadata={
            "name": "ItemIdentifier",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    creation_time: XmlDateTime = field(
        metadata={
            "name": "CreationTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    group_of_control_action_ref: ItemRefStructure | None = field(
        default=None,
        metadata={
            "name": "GroupOfControlActionRef",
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
    control_action_code: ControlActionCode = field(
        metadata={
            "name": "ControlActionCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    version: ControlActionVersion | None = field(
        default=None,
        metadata={
            "name": "Version",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    versioned_at_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "VersionedAtTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
