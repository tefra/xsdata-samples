from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DdsDiscoveryTypeEnumSimple(StrEnum):
    """
    :cvar DOMAIN_PARTICIPANT_USER_DATA_QOS: The USER_DATA QoS policy is
        used to advertise and discover available Service Instances
        hosted by each Domain Participant [cite{FO-PRS-
        DDSServiceDiscoveryProtocol}].
    :cvar TOPIC: A purpose-specific Topic is used to convey availability
        of Service Instances and how to bind against them [cite{FO-PRS-
        DDSServiceDiscoveryProtocol}].
    """

    DOMAIN_PARTICIPANT_USER_DATA_QOS = "DOMAIN-PARTICIPANT-USER-DATA-QOS"
    TOPIC = "TOPIC"
