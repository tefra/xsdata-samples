from __future__ import annotations

from dataclasses import dataclass

from siri.models.key_list_structure import KeyListStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class KeyList(KeyListStructure):
    """
    A list of alternative Key values for an element. (since SIRI 2.1).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
