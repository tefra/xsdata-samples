from __future__ import annotations

from dataclasses import dataclass

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ActionType:
    """
    Abstract Base type for all types of Actions.
    """
