from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


class CheckPointServiceEnumeration(StrEnum):
    """
    Allowed values for a CHECK CONSTRAINT.
    """

    SELFSERVICE_MACHINE = "selfserviceMachine"
    COUNTER_SERVICE = "counterService"
    OTHER = "other"
