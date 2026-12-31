from __future__ import annotations

from dataclasses import dataclass, field

from .network_frame_topic import NetworkFrameTopic

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DataObjectRequestGroupTopics:
    class Meta:
        global_type = False

    network_frame_topic: NetworkFrameTopic = field(
        metadata={
            "name": "NetworkFrameTopic",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
