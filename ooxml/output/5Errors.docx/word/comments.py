from ooxml.models.comments_1 import Comments1
from ooxml.models.ct_acc import CtR2
from ooxml.models.ct_comment_1 import CtComment1
from ooxml.models.ct_fonts_1 import CtFonts1
from ooxml.models.ct_p import CtP
from ooxml.models.ct_ppr import CtPpr
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.space_value import SpaceValue
from ooxml.models.st_hint import StHint
from xsdata.models.datatype import XmlDateTime


obj = Comments1(
    comment=[
        CtComment1(
            id=0,
            author='Shiguang Dong',
            date=XmlDateTime(2009, 7, 22, 19, 34, 0, 0, 0),
            choice=[
                CtP(
                    p_pr=CtPpr(
                        p_style=CtString2(
                            val='CommentText'
                        )
                    ),
                    choice=[
                        CtR2(
                            r_pr=CtRpr2(
                                choice=[
                                    CtString2(
                                        val='CommentReference'
                                    ),
                                ]
                            ),
                            choice=[
                                CtR2.AnnotationRef(

                                ),
                            ]
                        ),
                        CtR2(
                            r_pr=CtRpr2(
                                choice=[
                                    CtFonts1(
                                        hint=StHint.EAST_ASIA
                                    ),
                                ]
                            ),
                            choice=[
                                CtR2.T(
                                    value='First Comment'
                                ),
                            ]
                        ),
                    ],
                    rsid_r=b'\x00fE-',
                    rsid_rdefault=b'\x00fE-'
                ),
            ],
            initials='sd'
        ),
        CtComment1(
            id=11,
            author='Shiguang Dong',
            date=XmlDateTime(2009, 7, 22, 19, 34, 0, 0, 0),
            choice=[
                CtP(
                    p_pr=CtPpr(
                        p_style=CtString2(
                            val='CommentText'
                        )
                    ),
                    choice=[
                        CtR2(
                            r_pr=CtRpr2(
                                choice=[
                                    CtString2(
                                        val='CommentReference'
                                    ),
                                ]
                            ),
                            choice=[
                                CtR2.AnnotationRef(

                                ),
                            ]
                        ),
                        CtR2(
                            r_pr=CtRpr2(
                                choice=[
                                    CtFonts1(
                                        hint=StHint.EAST_ASIA
                                    ),
                                ]
                            ),
                            choice=[
                                CtR2.T(
                                    value='Second ',
                                    space=SpaceValue.PRESERVE
                                ),
                            ]
                        ),
                        CtR2(
                            r_pr=CtRpr2(
                                choice=[
                                    CtFonts1(
                                        hint=StHint.EAST_ASIA
                                    ),
                                ]
                            ),
                            choice=[
                                CtR2.T(
                                    value='Paragraph'
                                ),
                            ]
                        ),
                    ],
                    rsid_r=b'\x00fE-',
                    rsid_rdefault=b'\x00fE-'
                ),
            ],
            initials='sd'
        ),
    ]
)
