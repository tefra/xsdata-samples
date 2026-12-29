from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StStyleSort(StrEnum):
    NAME = "name"
    PRIORITY = "priority"
    DEFAULT = "default"
    FONT = "font"
    BASED_ON = "basedOn"
    TYPE = "type"
    VALUE_0000 = "0000"
    VALUE_0001 = "0001"
    VALUE_0002 = "0002"
    VALUE_0003 = "0003"
    VALUE_0004 = "0004"
    VALUE_0005 = "0005"
