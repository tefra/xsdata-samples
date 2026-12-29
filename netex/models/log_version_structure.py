from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)
from .log_entries_rel_structure import LogEntriesRelStructure
from .name_of_class import NameOfClass

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LogVersionStructure(GroupOfEntitiesVersionStructure):
    """
    Type for LOG.

    Attributes:
        log_entries: LOG ENTRies using LOG.
        name_of_log_entry_class: Name of LogEntry Class of LOG
    """

    class Meta:
        name = "Log_VersionStructure"

    log_entries: LogEntriesRelStructure | None = field(
        default=None,
        metadata={
            "name": "logEntries",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name_of_log_entry_class: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfLogEntryClass",
            "type": "Attribute",
        },
    )
