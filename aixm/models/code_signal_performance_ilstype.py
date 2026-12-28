from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.code_signal_performance_ilsbase_type_value import (
    CodeSignalPerformanceIlsbaseTypeValue,
)
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CodeSignalPerformanceIlstype:
    class Meta:
        name = "CodeSignalPerformanceILSType"

    value: str | CodeSignalPerformanceIlsbaseTypeValue | None = field(
        metadata={
            "pattern": r"^(?:OTHER(:([^\x00-#%-*,-/:;?@\[-\]_{}\x7f-\xa1\xab\xad\xb7\xbb\xbf\u2000-\u2043\u2045-\u2051\u2053-\u206f\u3000-\u3003\u3008-\u3011\u3014-\u301f]|_){1,58})?)$",
            "nillable": True,
        }
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"^(?:other:[^\x00-#%-*,-/:;?@\[-\]_{}\x7f-\xa1\xab\xad\xb7\xbb\xbf\u2000-\u2043\u2045-\u2051\u2053-\u206f\u3000-\u3003\u3008-\u3011\u3014-\u301f]{2,})$",
        },
    )
