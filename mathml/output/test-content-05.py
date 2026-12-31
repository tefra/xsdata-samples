from mathml.models.org.w3.pkg_1998.math.math_ml import Annotation
from mathml.models.org.w3.pkg_1998.math.math_ml import Apply
from mathml.models.org.w3.pkg_1998.math.math_ml import Bvar
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Lowlimit
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import SemanticsCiSemantics
from mathml.models.org.w3.pkg_1998.math.math_ml import Sum
from mathml.models.org.w3.pkg_1998.math.math_ml import Uplimit


obj = Math(
    choice=[
        Apply(
            choice=[
                Sum(

                ),
                Bvar(
                    ci_or_semantics_or_degree=[
                        SemanticsCiSemantics(
                            ci_or_semantics=Ci(
                                content=[
                                    'x',
                                ]
                            ),
                            annotation_or_annotation_xml=[
                                Annotation(
                                    content=[
                                        'testing semantics',
                                    ]
                                ),
                            ]
                        ),
                    ]
                ),
                Lowlimit(
                    choice=Ci(
                        content=[
                            'a',
                        ]
                    )
                ),
                Uplimit(
                    choice=Ci(
                        content=[
                            'b',
                        ]
                    )
                ),
                Apply(
                    choice=[
                        Ci(
                            content=[
                                'f',
                            ]
                        ),
                        Ci(
                            content=[
                                'x',
                            ]
                        ),
                    ]
                ),
            ]
        ),
    ]
)
