from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_mail_merge_data_type import CtMailMergeDataType
from ooxml.models.ct_mail_merge_dest import CtMailMergeDest
from ooxml.models.ct_mail_merge_doc_type import CtMailMergeDocType
from ooxml.models.ct_odso import CtOdso
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_rel_2 import CtRel2
from ooxml.models.ct_string_2 import CtString2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtMailMerge:
    class Meta:
        name = "CT_MailMerge"

    main_document_type: CtMailMergeDocType = field(
        metadata={
            "name": "mainDocumentType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    link_to_query: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "linkToQuery",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    data_type: CtMailMergeDataType = field(
        metadata={
            "name": "dataType",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    connect_string: CtString2 | None = field(
        default=None,
        metadata={
            "name": "connectString",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    query: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    data_source: CtRel2 | None = field(
        default=None,
        metadata={
            "name": "dataSource",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    header_source: CtRel2 | None = field(
        default=None,
        metadata={
            "name": "headerSource",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_suppress_blank_lines: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotSuppressBlankLines",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    destination: CtMailMergeDest | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    address_field_name: CtString2 | None = field(
        default=None,
        metadata={
            "name": "addressFieldName",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    mail_subject: CtString2 | None = field(
        default=None,
        metadata={
            "name": "mailSubject",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    mail_as_attachment: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "mailAsAttachment",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    view_merged_data: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "viewMergedData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    active_record: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "activeRecord",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    check_errors: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "checkErrors",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    odso: CtOdso | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
