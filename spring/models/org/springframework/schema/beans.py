from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from typing import ForwardRef

__NAMESPACE__ = "http://www.springframework.org/schema/beans"


@dataclass(kw_only=True)
class Alias:
    """
    Defines an alias for a bean (which can reside in a different definition
    resource).

    :ivar any_element:
    :ivar name: The name of the bean to define an alias for.
    :ivar alias: The alias name to define for the bean.
    """

    class Meta:
        name = "alias"
        namespace = "http://www.springframework.org/schema/beans"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    alias: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class ArgType:
    """
    Identifies an argument for a replaced method in the event of method
    overloading.

    :ivar match: Specification of the type of an overloaded method
        argument as a String. For convenience, this may be a substring
        of the fully-qualified class name. For example, all the
        following would match "java.lang.String":

        - java.lang.String
        - String
        - Str

        As the number of arguments will be checked also, this
        convenience can often be used to save typing.
    :ivar content:
    """

    class Meta:
        name = "arg-type"
        namespace = "http://www.springframework.org/schema/beans"

    match: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


class BeanAttributesAutowire(StrEnum):
    DEFAULT = "default"
    NO = "no"
    BY_NAME = "byName"
    BY_TYPE = "byType"
    CONSTRUCTOR = "constructor"


class BeansDefaultAutowire(StrEnum):
    DEFAULT = "default"
    NO = "no"
    BY_NAME = "byName"
    BY_TYPE = "byType"
    CONSTRUCTOR = "constructor"


@dataclass(kw_only=True)
class CollectionType:
    """
    :ivar value_type: The default Java type for nested values. Must be a
        fully-qualified class name.
    """

    class Meta:
        name = "collectionType"

    value_type: str | None = field(
        default=None,
        metadata={
            "name": "value-type",
            "type": "Attribute",
        },
    )


class DefaultableBoolean(StrEnum):
    DEFAULT = "default"
    TRUE = "true"
    FALSE = "false"


@dataclass(kw_only=True)
class Description:
    """
    Contains informative text describing the purpose of the enclosing
    element.

    Used primarily for user documentation of XML bean definition documents.
    """

    class Meta:
        name = "description"
        namespace = "http://www.springframework.org/schema/beans"

    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


@dataclass(kw_only=True)
class IdentifiedType:
    """
    The unique identifier for a bean.

    The scope of the identifier is the enclosing bean factory.

    :ivar id: The unique identifier for a bean. A bean id may not be
        used more than once within the same <beans> element.
    """

    class Meta:
        name = "identifiedType"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Idref:
    """
    The id of another bean in this factory or an external factory (parent
    or included factory).

    While a regular 'value' element could instead be used for the same
    effect, using idref indicates that the Spring container should check
    that the value actually corresponds to a bean id.

    :ivar any_element:
    :ivar bean: The name of the referenced bean.
    """

    class Meta:
        name = "idref"
        namespace = "http://www.springframework.org/schema/beans"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    bean: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Import:
    """
    Specifies an XML bean definition resource to import.

    :ivar any_element:
    :ivar resource: The relative resource location of the XML (bean
        definition) file to import, for example "myImport.xml" or
        "includes/myImport.xml" or "../myImport.xml".
    """

    class Meta:
        name = "import"
        namespace = "http://www.springframework.org/schema/beans"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    resource: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class LookupMethod:
    """
    A lookup method causes the IoC container to override the given method
    and return the bean with the name given in the bean attribute.

    This is a form of Method Injection. It is particularly useful as an
    alternative to implementing the BeanFactoryAware interface, in order to
    be able to make getBean() calls for non-singleton instances at runtime.
    In this case, Method Injection is a less invasive alternative.

    :ivar any_element:
    :ivar name: The name of the lookup method. This method may have
        arguments which will be passed on to the target constructor or
        factory method. Note that for backwards compatibility reasons,
        in a scenario with overloaded non-abstract methods of the given
        name, only the no-arg variant of a method will be turned into a
        container-driven lookup method. Consider using the @Lookup
        annotation for more specific demarcation.
    :ivar bean: The name of the bean in the current or ancestor
        factories that the lookup method should resolve to. Usually this
        bean will be a prototype, in which case the lookup method will
        return a distinct instance on every invocation. If not
        specified, the lookup method's return type will be used for a
        type-based lookup.
    """

    class Meta:
        name = "lookup-method"
        namespace = "http://www.springframework.org/schema/beans"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    bean: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class MetaBaseType:
    """
    :ivar key: The key name of the metadata attribute being defined.
    :ivar value: The value of the metadata attribute being defined (as a
        simple String).
    """

    class Meta:
        name = "metaType"

    key: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    value: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class Null:
    """
    Denotes a Java null value.

    Necessary because an empty "value" tag will resolve to an empty String,
    which will not be resolved to a null value unless a special
    PropertyEditor does so.
    """

    class Meta:
        name = "null"
        namespace = "http://www.springframework.org/schema/beans"

    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


@dataclass(kw_only=True)
class Prop:
    """
    The string value of the property.

    Note that whitespace is trimmed off to avoid unwanted whitespace caused
    by typical XML formatting.

    :ivar key: The key of the property entry.
    :ivar content:
    """

    class Meta:
        name = "prop"
        namespace = "http://www.springframework.org/schema/beans"

    key: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


@dataclass(kw_only=True)
class Ref:
    """
    Defines a reference to another bean in this factory or an external
    factory (parent or included factory).

    :ivar any_element:
    :ivar bean: The name of the referenced bean.
    :ivar parent: The name of the referenced bean in a parent factory.
    """

    class Meta:
        name = "ref"
        namespace = "http://www.springframework.org/schema/beans"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    bean: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    parent: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Value:
    """
    Contains a string representation of a property value.

    The property may be a string, or may be converted to the required type
    using the JavaBeans PropertyEditor machinery. This makes it possible
    for application developers to write custom PropertyEditor
    implementations that can convert strings to arbitrary target objects.

    Note that this is recommended for simple objects only. Configure more
    complex objects by populating JavaBean properties with references to
    other beans.

    :ivar type_value: The exact type that the value should be converted
        to. Only needed if the type of the target property or
        constructor argument is too generic: for example, in case of a
        collection element.
    :ivar content:
    """

    class Meta:
        name = "value"
        namespace = "http://www.springframework.org/schema/beans"

    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


@dataclass(kw_only=True)
class Attribute(MetaBaseType):
    """
    A qualifier element may contain attribute child elements as key-value
    pairs.

    These will be available for matching against attributes of a qualifier
    annotation on an autowired field or parameter if present.
    """

    class Meta:
        name = "attribute"
        namespace = "http://www.springframework.org/schema/beans"


@dataclass(kw_only=True)
class MapType(CollectionType):
    """
    :ivar description:
    :ivar entry:
    :ivar key_type: The default Java type for nested entry keys. Must be
        a fully-qualified class name.
    """

    class Meta:
        name = "mapType"

    description: Description | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/beans",
        },
    )
    entry: list[Entry] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/beans",
        },
    )
    key_type: str | None = field(
        default=None,
        metadata={
            "name": "key-type",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class MetaType(MetaBaseType):
    """
    Arbitrary metadata attached to a bean definition.
    """

    class Meta:
        name = "meta"
        namespace = "http://www.springframework.org/schema/beans"


@dataclass(kw_only=True)
class PropsType(CollectionType):
    class Meta:
        name = "propsType"

    prop: list[Prop] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/beans",
        },
    )


@dataclass(kw_only=True)
class ReplacedMethod:
    """
    Similar to the lookup method mechanism, the replaced-method element is
    used to control IoC container method overriding: Method Injection.

    This mechanism allows the overriding of a method with arbitrary code.

    :ivar arg_type:
    :ivar name: The name of the method whose implementation must be
        replaced by the IoC container. If this method is not overloaded,
        there is no need to use arg-type subelements. If this method is
        overloaded, arg-type subelements must be used for all override
        definitions for the method.
    :ivar replacer: Bean name of an implementation of the MethodReplacer
        interface in the current or ancestor factories. This may be a
        singleton or prototype bean. If it is a prototype, a new
        instance will be used for each method replacement. Singleton
        usage is the norm.
    """

    class Meta:
        name = "replaced-method"
        namespace = "http://www.springframework.org/schema/beans"

    arg_type: list[ArgType] = field(
        default_factory=list,
        metadata={
            "name": "arg-type",
            "type": "Element",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    replacer: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Map(MapType):
    """
    A mapping from a key to an object.

    Maps may be empty.

    :ivar merge: Enables/disables merging for collections when using
        parent/child beans.
    """

    class Meta:
        name = "map"
        namespace = "http://www.springframework.org/schema/beans"

    merge: DefaultableBoolean = field(
        default=DefaultableBoolean.DEFAULT,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Props(PropsType):
    """
    Props elements differ from map elements in that values must be strings.

    Props may be empty.

    :ivar merge: Enables/disables merging for collections when using
        parent/child beans.
    """

    class Meta:
        name = "props"
        namespace = "http://www.springframework.org/schema/beans"

    merge: DefaultableBoolean = field(
        default=DefaultableBoolean.DEFAULT,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Qualifier:
    """
    Bean definitions can provide qualifiers to match against annotations on
    a field or parameter for fine-grained autowire candidate resolution.
    """

    class Meta:
        name = "qualifier"
        namespace = "http://www.springframework.org/schema/beans"

    attribute: list[Attribute] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    type_value: str = field(
        default="org.springframework.beans.factory.annotation.Qualifier",
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    value: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ListOrSetType(CollectionType):
    class Meta:
        name = "listOrSetType"

    description: Description | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/beans",
        },
    )
    choice: list[
        Bean
        | Ref
        | Idref
        | Value
        | Null
        | Array
        | List
        | Set
        | Map
        | Props
        | object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bean",
                    "type": ForwardRef("Bean"),
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "ref",
                    "type": Ref,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "idref",
                    "type": Idref,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "value",
                    "type": Value,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "null",
                    "type": Null,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "array",
                    "type": ForwardRef("Array"),
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "list",
                    "type": ForwardRef("List"),
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "set",
                    "type": ForwardRef("Set"),
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "map",
                    "type": ForwardRef("Map"),
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "props",
                    "type": Props,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class PropertyType:
    """
    :ivar description:
    :ivar choice:
    :ivar name: The name of the property, following JavaBean naming
        conventions.
    :ivar ref_attribute: A short-cut alternative to a nested "<ref
        bean='...'/>".
    :ivar value_attribute: A short-cut alternative to a nested
        "<value>...</value>" element.
    """

    class Meta:
        name = "propertyType"

    description: Description | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/beans",
        },
    )
    choice: (
        MetaType
        | Bean
        | Ref
        | Idref
        | Value
        | Null
        | Array
        | List
        | Set
        | Map
        | Props
        | object
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "meta",
                    "type": MetaType,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "bean",
                    "type": ForwardRef("Bean"),
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "ref",
                    "type": Ref,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "idref",
                    "type": Idref,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "value",
                    "type": Value,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "null",
                    "type": Null,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "array",
                    "type": ForwardRef("Array"),
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "list",
                    "type": ForwardRef("List"),
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "set",
                    "type": ForwardRef("Set"),
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "map",
                    "type": ForwardRef("Map"),
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "props",
                    "type": Props,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    ref_attribute: str | None = field(
        default=None,
        metadata={
            "name": "ref",
            "type": "Attribute",
        },
    )
    value_attribute: str | None = field(
        default=None,
        metadata={
            "name": "value",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Array(ListOrSetType):
    """
    An array can contain multiple inner bean, ref, collection, or value
    elements.

    This configuration element will always result in an array, even when
    being defined, for example, as a value for a map with value type
    Object.

    :ivar merge: Enables/disables merging for collections when using
        parent/child beans.
    """

    class Meta:
        name = "array"
        namespace = "http://www.springframework.org/schema/beans"

    merge: DefaultableBoolean = field(
        default=DefaultableBoolean.DEFAULT,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class List(ListOrSetType):
    """
    A list can contain multiple inner bean, ref, collection, or value
    elements.

    A list can also map to an array type; the necessary conversion is
    performed automatically.

    :ivar merge: Enables/disables merging for collections when using
        parent/child beans.
    """

    class Meta:
        name = "list"
        namespace = "http://www.springframework.org/schema/beans"

    merge: DefaultableBoolean = field(
        default=DefaultableBoolean.DEFAULT,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Property(PropertyType):
    """
    Bean definitions can have zero or more properties.

    Property elements correspond to JavaBean setter methods exposed by the
    bean classes. Spring supports primitives, references to other beans in
    the same or related factories, lists, maps and properties.
    """

    class Meta:
        name = "property"
        namespace = "http://www.springframework.org/schema/beans"


@dataclass(kw_only=True)
class Set(ListOrSetType):
    """
    A set can contain multiple inner bean, ref, collection, or value
    elements.

    :ivar merge: Enables/disables merging for collections when using
        parent/child beans.
    """

    class Meta:
        name = "set"
        namespace = "http://www.springframework.org/schema/beans"

    merge: DefaultableBoolean = field(
        default=DefaultableBoolean.DEFAULT,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Bean(IdentifiedType):
    """
    Defines a single (usually named) bean.

    A bean definition may contain nested tags for constructor arguments,
    property values, lookup methods, and replaced methods. Mixing
    constructor injection and setter injection on the same bean is
    explicitly supported.

    :ivar description:
    :ivar choice:
    :ivar name: Can be used to create one or more aliases illegal in an
        (XML) id. Multiple aliases can be separated by any number of
        spaces, commas, or semi-colons (or indeed any mixture of the
        three).
    :ivar class_value: The fully-qualified name of the bean's class,
        unless it serves only as a parent definition for child bean
        definitions.
    :ivar parent: The name of the parent bean definition.

        Will use the bean class of the parent if none is specified, but
        can also override it. In the latter case, the child bean class
        must be compatible with the parent, i.e. accept the parent's
        property values and constructor argument values, if any.

        A child bean definition will inherit constructor argument
        values, property values and method overrides from the parent,
        with the option to add new values. If init method, destroy
        method, factory bean and/or factory method are specified, they
        will override the corresponding parent settings.

        The remaining settings will always be taken from the child
        definition: depends on, autowire mode, scope, lazy init.
    :ivar scope: The scope of this bean: typically "singleton" (one
        shared instance, which will be returned by all calls to getBean
        with the given id), or "prototype" (independent instance
        resulting from each call to getBean).

        By default, a bean will be a singleton, unless the bean has a
        parent bean definition in which case it will inherit the
        parent's scope.

        Singletons are most commonly used, and are ideal for
        multi-threaded service objects. Further scopes, such as
        "request" or "session", might be supported by extended bean
        factories (for example, in a web environment).

        Inner bean definitions inherit the scope of their containing
        bean definition, unless explicitly specified: The inner bean
        will be a singleton if the containing bean is a singleton, and a
        prototype if the containing bean is a prototype, etc.
    :ivar abstract: Is this bean "abstract", that is, not meant to be
        instantiated itself but rather just serving as parent for
        concrete child bean definitions? The default is "false". Specify
        "true" to tell the bean factory to not try to instantiate that
        particular bean in any case.

        Note: This attribute will not be inherited by child bean
        definitions. Hence, it needs to be specified per abstract bean
        definition.
    :ivar lazy_init: Indicates whether this bean is to be lazily
        initialized. If "false", it will be instantiated on startup by
        bean factories that perform eager initialization of singletons.
        The effective default is "false".

        Note: This attribute will not be inherited by child bean
        definitions. Hence, it needs to be specified per concrete bean
        definition. It can be shared through the 'default-lazy-init'
        attribute at the 'beans' level and potentially inherited from
        outer 'beans' defaults in case of nested 'beans' sections (for
        example, with different profiles).
    :ivar autowire: Controls whether bean properties are "autowired".
        This is an automagical process in which bean references don't
        need to be coded explicitly in the XML bean definition file, but
        rather the Spring container works out dependencies. The
        effective default is "no".

        There are 4 modes:

        1. "no" The traditional Spring default. No automagical wiring.
           Bean references must be defined in the XML file via the
           <ref/> element (or "ref" attribute). We recommend this in
           most cases as it makes documentation more explicit.

        Note that this default mode also allows for annotation-driven
        autowiring, if activated. "no" refers to externally driven
        autowiring only, not affecting any autowiring demands that the
        bean class itself expresses.

        2. "byName" Autowiring by property name. If a bean of class Cat
           exposes a "dog" property, Spring will try to set this to the
           value of the bean "dog" in the current container. If there is
           no matching bean by name, nothing special happens.
        3. "byType" Autowiring if there is exactly one bean of the
           property type in the container. If there is more than one, a
           fatal error is raised, and you cannot use byType autowiring
           for that bean. If there is none, nothing special happens.
        4. "constructor" Analogous to "byType" for constructor
           arguments. If there is not exactly one bean of the
           constructor argument type in the bean factory, a fatal error
           is raised.

        Note that explicit dependencies, i.e. "property" and
        "constructor-arg" elements, always override autowiring.

        Note: This attribute will not be inherited by child bean
        definitions. Hence, it needs to be specified per concrete bean
        definition. It can be shared through the 'default-autowire'
        attribute at the 'beans' level and potentially inherited from
        outer 'beans' defaults in case of nested 'beans' sections (for
        example, with different profiles).
    :ivar depends_on: The names of the beans that this bean depends on
        being initialized. The bean factory will guarantee that these
        beans get initialized before this bean.

        Note that dependencies are normally expressed through bean
        properties or constructor arguments. This property should just
        be necessary for other kinds of dependencies like statics
        (*ugh*) or database preparation on startup.

        Note: This attribute will not be inherited by child bean
        definitions. Hence, it needs to be specified per concrete bean
        definition.
    :ivar autowire_candidate: Indicates whether or not this bean should
        be considered when looking for matching candidates to satisfy
        another bean's autowiring requirements. Note that this does not
        affect explicit references by name, which will get resolved even
        if the specified bean is not marked as an autowire candidate.
    :ivar primary: Specifies that this bean should be given preference
        when multiple candidates are qualified to autowire a
        single-valued dependency. If exactly one 'primary' bean exists
        among the candidates, it will be the autowired value.
    :ivar init_method: The name of the custom initialization method to
        invoke after setting bean properties. The method must have no
        arguments, but may throw any exception.

        This is an alternative to implementing Spring's InitializingBean
        interface or marking a method with the PostConstruct annotation.
    :ivar destroy_method: The name of the custom destroy method to
        invoke on bean factory shutdown. The method must have no
        arguments, but may throw any exception.

        This is an alternative to implementing Spring's DisposableBean
        interface or the standard Java Closeable/AutoCloseable
        interface, or marking a method with the PreDestroy annotation.

        Note: Only invoked on beans whose lifecycle is under the full
        control of the factory - which is always the case for
        singletons, but not guaranteed for any other scope.
    :ivar factory_method: The name of a factory method to use to create
        this object. Use constructor-arg elements to specify arguments
        to the factory method, if it takes arguments. Autowiring does
        not apply to factory methods.

        If the "class" attribute is present, the factory method will be
        a static method on the class specified by the "class" attribute
        on this bean definition. Often this will be the same class as
        that of the constructed object - for example, when the factory
        method is used as an alternative to a constructor. However, it
        may be on a different class. In that case, the created object
        will *not* be of the class specified in the "class" attribute.
        This is analogous to FactoryBean behavior.

        If the "factory-bean" attribute is present, the "class"
        attribute is not used, and the factory method will be an
        instance method on the object returned from a getBean call with
        the specified bean name. The factory bean may be defined as a
        singleton or a prototype.

        The factory method can have any number of arguments. Autowiring
        is not supported. Use indexed constructor-arg elements in
        conjunction with the factory-method attribute.

        Setter Injection can be used in conjunction with a factory
        method. Method Injection cannot, as the factory method returns
        an instance, which will be used when the container creates the
        bean.
    :ivar factory_bean: Alternative to class attribute for
        factory-method usage. If this is specified, no class attribute
        should be used. This must be set to the name of a bean in the
        current or ancestor factories that contains the relevant factory
        method. This allows the factory itself to be configured using
        Dependency Injection, and an instance (rather than static)
        method to be used.
    :ivar other_attributes:
    """

    class Meta:
        name = "bean"
        namespace = "http://www.springframework.org/schema/beans"

    description: Description | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    choice: list[
        MetaType
        | ConstructorArg
        | Property
        | Qualifier
        | LookupMethod
        | ReplacedMethod
        | object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "meta",
                    "type": MetaType,
                },
                {
                    "name": "constructor-arg",
                    "type": ForwardRef("ConstructorArg"),
                },
                {
                    "name": "property",
                    "type": Property,
                },
                {
                    "name": "qualifier",
                    "type": Qualifier,
                },
                {
                    "name": "lookup-method",
                    "type": LookupMethod,
                },
                {
                    "name": "replaced-method",
                    "type": ReplacedMethod,
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    class_value: str | None = field(
        default=None,
        metadata={
            "name": "class",
            "type": "Attribute",
        },
    )
    parent: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    scope: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    abstract: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lazy_init: DefaultableBoolean = field(
        default=DefaultableBoolean.DEFAULT,
        metadata={
            "name": "lazy-init",
            "type": "Attribute",
        },
    )
    autowire: BeanAttributesAutowire = field(
        default=BeanAttributesAutowire.DEFAULT,
        metadata={
            "type": "Attribute",
        },
    )
    depends_on: str | None = field(
        default=None,
        metadata={
            "name": "depends-on",
            "type": "Attribute",
        },
    )
    autowire_candidate: DefaultableBoolean = field(
        default=DefaultableBoolean.DEFAULT,
        metadata={
            "name": "autowire-candidate",
            "type": "Attribute",
        },
    )
    primary: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    init_method: str | None = field(
        default=None,
        metadata={
            "name": "init-method",
            "type": "Attribute",
        },
    )
    destroy_method: str | None = field(
        default=None,
        metadata={
            "name": "destroy-method",
            "type": "Attribute",
        },
    )
    factory_method: str | None = field(
        default=None,
        metadata={
            "name": "factory-method",
            "type": "Attribute",
        },
    )
    factory_bean: str | None = field(
        default=None,
        metadata={
            "name": "factory-bean",
            "type": "Attribute",
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class Beans:
    """
    Container for <bean> and other elements, typically the root element in
    the document.

    Allows the definition of default values for all nested bean
    definitions. May itself be nested for the purpose of defining a subset
    of beans with certain default values or to be registered only when
    certain profile(s) are active. Any such nested <beans> element must be
    declared as the last element in the document.

    :ivar description:
    :ivar choice:
    :ivar beans:
    :ivar profile: The set of profiles for which this <beans> element
        should be parsed. Multiple profiles can be separated by spaces,
        commas, or semi-colons.

        If one or more of the specified profiles are active at time of
        parsing, the <beans> element will be parsed, and all of its
        <bean> elements registered, &lt;import&gt; elements followed,
        etc. If none of the specified profiles are active at time of
        parsing, then the entire element and its contents will be
        ignored.

        If a profile is prefixed with the NOT operator '!', for example,

        <beans profile="p1,!p2">

        indicates that the <beans> element should be parsed if profile
        "p1" is active or if profile "p2" is not active.

        Profiles are activated in one of two ways: Programmatic:
        ConfigurableEnvironment#setActiveProfiles(String...)
        ConfigurableEnvironment#setDefaultProfiles(String...)

        Properties (typically through -D system properties, environment
        variables, or servlet context init params):
        spring.profiles.active=p1,p2 spring.profiles.default=p1,p2
    :ivar default_lazy_init: The default 'lazy-init' value; see the
        documentation for the 'lazy-init' attribute of the 'bean'
        element. The default is "default", indicating inheritance from
        outer 'beans' sections in case of nesting, otherwise falling
        back to "false".
    :ivar default_merge: The default 'merge' value; see the
        documentation for the 'merge' attribute of the various
        collection elements. The default is "default", indicating
        inheritance from outer 'beans' sections in case of nesting,
        otherwise falling back to "false".
    :ivar default_autowire: The default 'autowire' value; see the
        documentation for the 'autowire' attribute of the 'bean'
        element. The default is "default", indicating inheritance from
        outer 'beans' sections in case of nesting, otherwise falling
        back to "no" (i.e. no externally driven autowiring).
    :ivar default_autowire_candidates: A default bean name pattern for
        identifying autowire candidates: for example, "*Service",
        "data*", "*Service*", "data*Service". Also accepts a
        comma-separated list of patterns: for example, "*Service,*Dao".
        See the documentation for the 'autowire-candidate' attribute of
        the 'bean' element for the semantic details of autowire
        candidate beans.
    :ivar default_init_method: The default 'init-method' value; see the
        documentation for the 'init-method' attribute of the 'bean'
        element.
    :ivar default_destroy_method: The default 'destroy-method' value;
        see the documentation for the 'destroy-method' attribute of the
        'bean' element.
    :ivar other_attributes:
    """

    class Meta:
        name = "beans"
        namespace = "http://www.springframework.org/schema/beans"

    description: Description | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    choice: list[Import | Alias | Bean | object] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "import",
                    "type": Import,
                },
                {
                    "name": "alias",
                    "type": Alias,
                },
                {
                    "name": "bean",
                    "type": Bean,
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )
    beans: list[Beans] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    profile: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    default_lazy_init: DefaultableBoolean = field(
        default=DefaultableBoolean.DEFAULT,
        metadata={
            "name": "default-lazy-init",
            "type": "Attribute",
        },
    )
    default_merge: DefaultableBoolean = field(
        default=DefaultableBoolean.DEFAULT,
        metadata={
            "name": "default-merge",
            "type": "Attribute",
        },
    )
    default_autowire: BeansDefaultAutowire = field(
        default=BeansDefaultAutowire.DEFAULT,
        metadata={
            "name": "default-autowire",
            "type": "Attribute",
        },
    )
    default_autowire_candidates: str | None = field(
        default=None,
        metadata={
            "name": "default-autowire-candidates",
            "type": "Attribute",
        },
    )
    default_init_method: str | None = field(
        default=None,
        metadata={
            "name": "default-init-method",
            "type": "Attribute",
        },
    )
    default_destroy_method: str | None = field(
        default=None,
        metadata={
            "name": "default-destroy-method",
            "type": "Attribute",
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class ConstructorArg:
    """
    Bean definitions can specify zero or more constructor arguments.

    This is an alternative to "autowire constructor". Arguments correspond
    to either a specific index of the constructor argument list or are
    supposed to be matched generically by type.

    Note: A single generic argument value will just be used once, rather
    than potentially matched multiple times.

    constructor-arg elements are also used in conjunction with the
    factory-method element to construct beans using static or instance
    factory methods.

    :ivar description:
    :ivar choice:
    :ivar index: The exact index of the argument in the constructor
        argument list. Only needed to avoid ambiguities, for example, in
        case of 2 arguments of the exact same type.
    :ivar type_value: The exact type of the constructor argument. Only
        needed to avoid ambiguities, for example, in case of 2 single
        argument constructors that can both be converted from a String.
    :ivar name: The exact name of the argument in the constructor
        argument list. Only needed to avoid ambiguities, for example, in
        case of 2 arguments of the exact same type. Note: This requires
        debug symbols to be stored in the class file in order to
        introspect argument names!
    :ivar ref_attribute: A short-cut alternative to a nested "<ref
        bean='...'/>" element.
    :ivar value_attribute: A short-cut alternative to a nested
        "<value>...<value/>" element.
    """

    class Meta:
        name = "constructor-arg"
        namespace = "http://www.springframework.org/schema/beans"

    description: Description | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    choice: (
        Bean
        | Ref
        | Idref
        | Value
        | Null
        | Array
        | List
        | Set
        | Map
        | Props
        | object
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bean",
                    "type": Bean,
                },
                {
                    "name": "ref",
                    "type": Ref,
                },
                {
                    "name": "idref",
                    "type": Idref,
                },
                {
                    "name": "value",
                    "type": Value,
                },
                {
                    "name": "null",
                    "type": Null,
                },
                {
                    "name": "array",
                    "type": Array,
                },
                {
                    "name": "list",
                    "type": List,
                },
                {
                    "name": "set",
                    "type": Set,
                },
                {
                    "name": "map",
                    "type": Map,
                },
                {
                    "name": "props",
                    "type": Props,
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )
    index: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ref_attribute: str | None = field(
        default=None,
        metadata={
            "name": "ref",
            "type": "Attribute",
        },
    )
    value_attribute: str | None = field(
        default=None,
        metadata={
            "name": "value",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Key:
    """
    A key element can contain an inner bean, ref, value, or collection.
    """

    class Meta:
        name = "key"
        namespace = "http://www.springframework.org/schema/beans"

    description: Description | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    choice: list[
        Bean
        | Ref
        | Idref
        | Value
        | Null
        | Array
        | List
        | Set
        | Map
        | Props
        | object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bean",
                    "type": Bean,
                },
                {
                    "name": "ref",
                    "type": Ref,
                },
                {
                    "name": "idref",
                    "type": Idref,
                },
                {
                    "name": "value",
                    "type": Value,
                },
                {
                    "name": "null",
                    "type": Null,
                },
                {
                    "name": "array",
                    "type": Array,
                },
                {
                    "name": "list",
                    "type": List,
                },
                {
                    "name": "set",
                    "type": Set,
                },
                {
                    "name": "map",
                    "type": Map,
                },
                {
                    "name": "props",
                    "type": Props,
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class EntryType:
    """
    :ivar key:
    :ivar description:
    :ivar choice:
    :ivar key_attribute: Each map element must specify its key as
        attribute or as child element. A key attribute is always a
        String value.
    :ivar key_ref: A short-cut alternative to a to a "key" element with
        a nested "<ref bean='...'/>".
    :ivar value_attribute: A short-cut alternative to a nested
        "<value>...</value>" element.
    :ivar value_ref: A short-cut alternative to a nested "<ref
        bean='...'/>".
    :ivar value_type: A short-cut alternative to a 'type' attribute on a
        nested "<value type='...' >...</value>" element.
    """

    class Meta:
        name = "entryType"

    key: Key | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/beans",
        },
    )
    description: Description | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/beans",
        },
    )
    choice: list[
        Bean
        | Ref
        | Idref
        | Value
        | Null
        | Array
        | List
        | Set
        | Map
        | Props
        | object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bean",
                    "type": Bean,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "ref",
                    "type": Ref,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "idref",
                    "type": Idref,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "value",
                    "type": Value,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "null",
                    "type": Null,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "array",
                    "type": Array,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "list",
                    "type": List,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "set",
                    "type": Set,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "map",
                    "type": Map,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "props",
                    "type": Props,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )
    key_attribute: str | None = field(
        default=None,
        metadata={
            "name": "key",
            "type": "Attribute",
        },
    )
    key_ref: str | None = field(
        default=None,
        metadata={
            "name": "key-ref",
            "type": "Attribute",
        },
    )
    value_attribute: str | None = field(
        default=None,
        metadata={
            "name": "value",
            "type": "Attribute",
        },
    )
    value_ref: str | None = field(
        default=None,
        metadata={
            "name": "value-ref",
            "type": "Attribute",
        },
    )
    value_type: str | None = field(
        default=None,
        metadata={
            "name": "value-type",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Entry(EntryType):
    """
    A map entry can be an inner bean, ref, value, or collection.

    The key of the entry is given by the "key" attribute or child element.
    """

    class Meta:
        name = "entry"
        namespace = "http://www.springframework.org/schema/beans"
