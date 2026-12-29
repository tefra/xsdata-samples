from ooxml.models.ct_acc import CtR2
from ooxml.models.ct_body import CtBody
from ooxml.models.ct_doc_part import CtDocPart
from ooxml.models.ct_doc_part_behavior import CtDocPartBehavior
from ooxml.models.ct_doc_part_behaviors import CtDocPartBehaviors
from ooxml.models.ct_doc_part_category import CtDocPartCategory
from ooxml.models.ct_doc_part_gallery import CtDocPartGallery
from ooxml.models.ct_doc_part_name import CtDocPartName
from ooxml.models.ct_doc_part_pr import CtDocPartPr
from ooxml.models.ct_doc_part_type import CtDocPartType
from ooxml.models.ct_doc_part_types import CtDocPartTypes
from ooxml.models.ct_doc_parts import CtDocParts
from ooxml.models.ct_guid import CtGuid
from ooxml.models.ct_p import CtP
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.glossary_document import GlossaryDocument
from ooxml.models.st_doc_part_behavior import StDocPartBehavior
from ooxml.models.st_doc_part_gallery import StDocPartGallery
from ooxml.models.st_doc_part_type import StDocPartType


obj = GlossaryDocument(
    doc_parts=CtDocParts(
        doc_part=[
            CtDocPart(
                doc_part_pr=CtDocPartPr(
                    name=CtDocPartName(
                        val='DefaultPlaceholder_22675703'
                    ),
                    category=CtDocPartCategory(
                        name=CtString2(
                            val='General'
                        ),
                        gallery=CtDocPartGallery(
                            val=StDocPartGallery.PLACEHOLDER
                        )
                    ),
                    types=CtDocPartTypes(
                        type_value=[
                            CtDocPartType(
                                val=StDocPartType.BB_PLC_HDR
                            ),
                        ]
                    ),
                    behaviors=CtDocPartBehaviors(
                        behavior=[
                            CtDocPartBehavior(
                                val=StDocPartBehavior.CONTENT
                            ),
                        ]
                    ),
                    guid=CtGuid(
                        val='{4ECB49F5-31EE-4FD5-A2E0-BCD753EBA3F4}'
                    )
                ),
                doc_part_body=CtBody(
                    choice=[
                        CtP(
                            choice=[
                                CtR2(
                                    r_pr=CtRpr2(
                                        choice=[
                                            CtString2(
                                                val='PlaceholderText'
                                            ),
                                        ]
                                    ),
                                    choice=[
                                        CtR2.T(
                                            value='Click here to enter text.'
                                        ),
                                    ],
                                    rsid_rpr=b'\x00\xdd])'
                                ),
                            ],
                            rsid_r=b'\x00\x00\x00\x00',
                            rsid_rdefault=b'\x00\x14i\xa6'
                        ),
                    ]
                )
            ),
        ]
    )
)
