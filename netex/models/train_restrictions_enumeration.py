from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TrainRestrictionsEnumeration(StrEnum):
    """
    Allowed values for TRAIN RESTRICTIONs.
    """

    ANY_TRAIN = "anyTrain"
    RESTRICTED = "restricted"
    SPECIFIED_TRAIN_ONLY = "specifiedTrainOnly"
    SPECIFIED_TRAINS_ONLY = "specifiedTrainsOnly"
    SPECIFIED_TRAIN_AND_CONNECTIONS = "specifiedTrainAndConnections"
