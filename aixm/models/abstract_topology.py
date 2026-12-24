from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_topology_type import AbstractTopologyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractTopology(AbstractTopologyType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
