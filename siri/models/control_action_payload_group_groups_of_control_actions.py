from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.control_action_ref_structure import ControlActionRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.situation_ref import SituationRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionPayloadGroupGroupsOfControlActions:
    """
    :ivar group_of_control_actions: Describes a group of control action
    """

    class Meta:
        global_type = False

    group_of_control_actions: list[
        ControlActionPayloadGroupGroupsOfControlActions.GroupOfControlActions
    ] = field(
        default_factory=list,
        metadata={
            "name": "GroupOfControlActions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class GroupOfControlActions:
        """
        :ivar group_of_control_actions_code: Identification of the set:
            can be the Master Case / Situation Id
        :ivar purpose_of_grouping: Functional purpose for which GROUPs
            of CONTROL ACTIONs is defined.
        :ivar description: Contains a generic textual description of the
            Control Action Set (reason for creation the set, etc.)
        :ivar master_control_case_ref_or_situation_ref:
        :ivar added_control_actions: Codes of Control Actions added to
            the set (group)
        :ivar removed_control_actions: Codes of Control Actions removed
            from the set (group)
        """

        group_of_control_actions_code: str = field(
            metadata={
                "name": "GroupOfControlActionsCode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
        )
        purpose_of_grouping: NaturalLanguageStringStructure | None = field(
            default=None,
            metadata={
                "name": "PurposeOfGrouping",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        description: list[NaturalLanguageStringStructure] = field(
            default_factory=list,
            metadata={
                "name": "Description",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        master_control_case_ref_or_situation_ref: (
            ControlActionRefStructure | SituationRef
        ) = field(
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "MasterControlCaseRef",
                        "type": ControlActionRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "SituationRef",
                        "type": SituationRef,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            }
        )
        added_control_actions: (
            ControlActionPayloadGroupGroupsOfControlActions.GroupOfControlActions.AddedControlActions
            | None
        ) = field(
            default=None,
            metadata={
                "name": "AddedControlActions",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        removed_control_actions: (
            ControlActionPayloadGroupGroupsOfControlActions.GroupOfControlActions.RemovedControlActions
            | None
        ) = field(
            default=None,
            metadata={
                "name": "RemovedControlActions",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )

        @dataclass(kw_only=True)
        class AddedControlActions:
            """
            :ivar added_control_action_ref: Control Action Code
            """

            added_control_action_ref: list[ControlActionRefStructure] = field(
                default_factory=list,
                metadata={
                    "name": "AddedControlActionRef",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                    "min_occurs": 1,
                },
            )

        @dataclass(kw_only=True)
        class RemovedControlActions:
            """
            :ivar removed_control_action_ref: Control Action Code
            """

            removed_control_action_ref: list[ControlActionRefStructure] = (
                field(
                    default_factory=list,
                    metadata={
                        "name": "RemovedControlActionRef",
                        "type": "Element",
                        "namespace": "http://www.siri.org.uk/siri",
                        "min_occurs": 1,
                    },
                )
            )
