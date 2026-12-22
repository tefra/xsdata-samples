from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.parameterised_action_structure import (
    ParameterisedActionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PushedActionStructure(ParameterisedActionStructure):
    """
    Type for publication action.

    :ivar before_notices: Whether reminders should be sent.
    :ivar clear_notice: Whether a clearing notice should be displayed.
    """

    before_notices: PushedActionStructure.BeforeNotices | None = field(
        default=None,
        metadata={
            "name": "BeforeNotices",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    clear_notice: bool | None = field(
        default=None,
        metadata={
            "name": "ClearNotice",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class BeforeNotices:
        """
        :ivar interval: Intervals before validity start date to send
            reminders.
        """

        interval: list[XmlDuration] = field(
            default_factory=list,
            metadata={
                "name": "Interval",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
