from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.extensions_1 import Extensions1
from siri.models.monitoring_type_enumeration import MonitoringTypeEnumeration
from siri.models.monitoring_validity_condition_structure import (
    MonitoringValidityConditionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MonitoringInformationStructure:
    """
    Allowed values for the monitoring conditions (frequency of measurement,
    etc): an automatic monitoring of the status of a lift with pushed alert
    in case of incident is very different from a daily manual/visual check.

    :ivar monitoring_interval: Mean time interval between two
        measurements.
    :ivar monitoring_type: How monitoring is automatic, manual, etc.
    :ivar monitoring_period: When the monitoring is in effect. If absent
        always.
    :ivar extensions:
    """

    monitoring_interval: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MonitoringInterval",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitoring_type: MonitoringTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "MonitoringType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitoring_period: MonitoringValidityConditionStructure | None = field(
        default=None,
        metadata={
            "name": "MonitoringPeriod",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
