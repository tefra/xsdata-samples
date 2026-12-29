from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ValidityConditionDummy(DataManagedObjectStructure):
    """
    Condition used in order to characterise a given VERSION of a VERSION
    FRAME.

    A VALIDITY CONDITION consists of a parameter (e.g. date, triggering
    event, etc) and its type of application (e.g. for, from, until, etc.).
    """

    class Meta:
        name = "ValidityCondition_Dummy"
        namespace = "http://www.netex.org.uk/netex"
