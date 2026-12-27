from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DdsResourceIdentifierTypeEnumSimple(StrEnum):
    """
    :cvar INSTANCE_ID: In-band instance identification fields are used
        to discriminate samples related to specific Service Instances
        sharing the same DDS Topics FO_PRS_DDSServiceDiscoveryProtocol.
    :cvar PARTITION: The DDS PARTITION QoS policy is used to isolate DDS
        Topics related to specific Service Instances
        FO_PRS_DDSServiceDiscoveryProtocol.
    :cvar TOPIC_PREFIX: Unique prefixes are assigned to DDS Topics
        related to specific Service Instances
        FO_PRS_DDSServiceDiscoveryProtocol.
    """

    INSTANCE_ID = "INSTANCE-ID"
    PARTITION = "PARTITION"
    TOPIC_PREFIX = "TOPIC-PREFIX"
