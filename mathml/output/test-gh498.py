from mathml.models.org.w3.pkg_1998.math.math_ml import Annotation
from mathml.models.org.w3.pkg_1998.math.math_ml import Apply
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Csymbol
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import SemanticsContexpSemantics


obj = Math(
    choice=[
        Apply(
            choice=[
                SemanticsContexpSemantics(
                    choice=Csymbol(
                        content=[
                            'OP',
                        ],
                        id='operation'
                    ),
                    annotation_or_annotation_xml=[
                        Annotation(
                            content=[
                                'OPERATOR',
                            ]
                        ),
                    ]
                ),
                SemanticsContexpSemantics(
                    choice=Ci(
                        content=[
                            'x',
                        ],
                        id='input'
                    ),
                    annotation_or_annotation_xml=[
                        Annotation(
                            content=[
                                'INPUT',
                            ]
                        ),
                    ]
                ),
            ]
        ),
    ]
)
