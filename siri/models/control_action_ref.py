from __future__ import annotations

from dataclasses import dataclass

from siri.models.control_action_ref_structure import ControlActionRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionRef(ControlActionRefStructure):
    """
    Reference to a ControlAction associated with the element.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
