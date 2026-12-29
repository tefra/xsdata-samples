from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPurposeOfJourneyPartitionRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    PurposeOfJourneyPartition.
    """

    PURPOSE_OF_JOURNEY_PARTITION = "PurposeOfJourneyPartition"
