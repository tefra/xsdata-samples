from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DdsServiceInstanceResourceIdentifierTypeEnumSimple(StrEnum):
    """
    :cvar INSTANCE_ID: In-band instance identification fields are used
        to discriminate samples related to specific Service Instances
        sharing the same DDS Topics

        * Partitions: -
        * Topics:
          ara.com://services/<InterfaceId>/<Major>.<<Minor>/<TopicName>
    :cvar PARTITION: The DDS PARTITION QoS policy is used to isolate DDS
        Topics related to specific Service Instances

        * Partitions: ara.com://services/<InterfaceId>/<InstanceId>
        * Topics:
          ara.com://services/<InterfaceId>/<Major>.<Minor>/<TopicName>
    :cvar TOPIC_PREFIX: Unique prefixes are assigned to DDS Topics
        related to specific Service Instances

        * Partitions: -
        * Topics:
          ara.com://services/<InterfaceId>/<InstanceId>/<TopicName>
    """

    INSTANCE_ID = "INSTANCE-ID"
    PARTITION = "PARTITION"
    TOPIC_PREFIX = "TOPIC-PREFIX"
