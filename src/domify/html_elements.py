# ruff: noqa: RUF012, PLC0414

from __future__ import annotations

from functools import partial

from domify import validators as v
from domify.base_element import BaseElement
from domify.base_element import RawTextNode as RawTextNode
from domify.base_element import TextNode as TextNode

# begin automatic


class HtmlElement(BaseElement):
    """
    Base class for html elements, contains global attributes.
    """

    global_attributes = {
        "accesskey": v.attribute_all(
            v.attribute_unique_set, lambda x: max(len(t) for t in str(x).split()) <= 1
        ),
        "autocapitalize": {"on", "off", "none", "sentences", "words", "characters"},
        "autocorrect": {"on", "off", ""},
        "autofocus": v.attribute_bool,
        "class": v.attribute_str,
        "contenteditable": {"true", "false", "plaintext-only", ""},
        "customelementregistry": v.attribute_bool,
        "dir": {"ltr", "rtl", "auto"},
        "draggable": {"true", "false"},
        "enterkeyhint": {"enter", "done", "go", "next", "previous", "search", "send"},
        "headingoffset": partial(v.attribute_int, ge=0, le=8),
        "headingreset": v.attribute_bool,
        "hidden": {"until-found", "hidden", ""},
        "id": v.attribute_str,
        "inert": v.attribute_bool,
        "inputmode": {
            "none",
            "text",
            "tel",
            "email",
            "url",
            "numeric",
            "decimal",
            "search",
        },
        "is": v.attribute_str,
        "itemid": v.attribute_str,
        "itemprop": v.attribute_unique_set,
        "itemref": v.attribute_unique_set,
        "itemscope": v.attribute_bool,
        "itemtype": v.attribute_unique_set,
        "lang": v.attribute_str,
        "nonce": v.attribute_str,
        "popover": {"auto", "manual", "hint", ""},
        "slot": v.attribute_str,
        "spellcheck": {"true", "false", ""},
        "style": v.attribute_str,
        "tabindex": v.attribute_int,
        "title": v.attribute_str,
        "translate": {"yes", "no", ""},
        "writingsuggestions": {"true", "false", ""},
        "onauxclick": v.attribute_str,
        "onbeforeinput": v.attribute_str,
        "onbeforematch": v.attribute_str,
        "onbeforetoggle": v.attribute_str,
        "onblur": v.attribute_str,
        "oncancel": v.attribute_str,
        "oncanplay": v.attribute_str,
        "oncanplaythrough": v.attribute_str,
        "onchange": v.attribute_str,
        "onclick": v.attribute_str,
        "onclose": v.attribute_str,
        "oncommand": v.attribute_str,
        "oncontextlost": v.attribute_str,
        "oncontextmenu": v.attribute_str,
        "oncontextrestored": v.attribute_str,
        "oncopy": v.attribute_str,
        "oncuechange": v.attribute_str,
        "oncut": v.attribute_str,
        "ondblclick": v.attribute_str,
        "ondrag": v.attribute_str,
        "ondragend": v.attribute_str,
        "ondragenter": v.attribute_str,
        "ondragleave": v.attribute_str,
        "ondragover": v.attribute_str,
        "ondragstart": v.attribute_str,
        "ondrop": v.attribute_str,
        "ondurationchange": v.attribute_str,
        "onemptied": v.attribute_str,
        "onended": v.attribute_str,
        "onerror": v.attribute_str,
        "onfocus": v.attribute_str,
        "onformdata": v.attribute_str,
        "oninput": v.attribute_str,
        "oninvalid": v.attribute_str,
        "onkeydown": v.attribute_str,
        "onkeypress": v.attribute_str,
        "onkeyup": v.attribute_str,
        "onload": v.attribute_str,
        "onloadeddata": v.attribute_str,
        "onloadedmetadata": v.attribute_str,
        "onloadstart": v.attribute_str,
        "onmousedown": v.attribute_str,
        "onmouseenter": v.attribute_str,
        "onmouseleave": v.attribute_str,
        "onmousemove": v.attribute_str,
        "onmouseout": v.attribute_str,
        "onmouseover": v.attribute_str,
        "onmouseup": v.attribute_str,
        "onpaste": v.attribute_str,
        "onpause": v.attribute_str,
        "onplay": v.attribute_str,
        "onplaying": v.attribute_str,
        "onprogress": v.attribute_str,
        "onratechange": v.attribute_str,
        "onreset": v.attribute_str,
        "onresize": v.attribute_str,
        "onscroll": v.attribute_str,
        "onscrollend": v.attribute_str,
        "onsecuritypolicyviolation": v.attribute_str,
        "onseeked": v.attribute_str,
        "onseeking": v.attribute_str,
        "onselect": v.attribute_str,
        "onslotchange": v.attribute_str,
        "onstalled": v.attribute_str,
        "onsubmit": v.attribute_str,
        "onsuspend": v.attribute_str,
        "ontimeupdate": v.attribute_str,
        "ontoggle": v.attribute_str,
        "onvolumechange": v.attribute_str,
        "onwaiting": v.attribute_str,
        "onwheel": v.attribute_str,
    }


class A(HtmlElement):
    """
    Hyperlink
    """

    element_attributes = {
        "download": v.attribute_str,
        "href": v.attribute_str,
        "hreflang": v.attribute_str,
        "ping": v.attribute_str,
        "referrerpolicy": v.attribute_str,
        "rel": v.attribute_unique_set,
        "target": v.attribute_str,
        "type": v.attribute_str,
    }


class Abbr(HtmlElement):
    """
    Abbreviation
    """


class Address(HtmlElement):
    """
    Contact information for a page or article element
    """


class Area(HtmlElement):
    """
    Hyperlink or dead area on an image map
    """

    is_empty = True
    element_attributes = {
        "alt": v.attribute_str,
        "coords": v.attribute_str,
        "download": v.attribute_str,
        "href": v.attribute_str,
        "ping": v.attribute_str,
        "referrerpolicy": v.attribute_str,
        "rel": v.attribute_unique_set,
        "shape": {"circle", "default", "poly", "rect"},
        "target": v.attribute_str,
    }


class Article(HtmlElement):
    """
    Self-contained syndicatable or reusable composition
    """


class Aside(HtmlElement):
    """
    Sidebar for tangentially related content
    """


class Audio(HtmlElement):
    """
    Audio player
    """

    element_attributes = {
        "autoplay": v.attribute_bool,
        "controls": v.attribute_bool,
        "crossorigin": {"anonymous", "use-credentials", ""},
        "loading": {"lazy", "eager"},
        "loop": v.attribute_bool,
        "muted": v.attribute_bool,
        "preload": {"none", "metadata", "auto", ""},
        "src": v.attribute_str,
    }


class B(HtmlElement):
    """
    Keywords
    """


class Base(HtmlElement):
    """
    Base URL and default target navigable for hyperlinks and forms
    """

    is_empty = True
    element_attributes = {"href": v.attribute_str, "target": v.attribute_str}


class Bdi(HtmlElement):
    """
    Text directionality isolation
    """


class Bdo(HtmlElement):
    """
    Text directionality formatting
    """

    element_attributes = {"dir": {"ltr", "rtl"}}


class Blockquote(HtmlElement):
    """
    A section quoted from another source
    """

    element_attributes = {"cite": v.attribute_str}


class Body(HtmlElement):
    """
    Document body
    """

    element_attributes = {
        "onafterprint": v.attribute_str,
        "onbeforeprint": v.attribute_str,
        "onbeforeunload": v.attribute_str,
        "onhashchange": v.attribute_str,
        "onlanguagechange": v.attribute_str,
        "onmessage": v.attribute_str,
        "onmessageerror": v.attribute_str,
        "onoffline": v.attribute_str,
        "ononline": v.attribute_str,
        "onpagehide": v.attribute_str,
        "onpagereveal": v.attribute_str,
        "onpageshow": v.attribute_str,
        "onpageswap": v.attribute_str,
        "onpopstate": v.attribute_str,
        "onrejectionhandled": v.attribute_str,
        "onstorage": v.attribute_str,
        "onunhandledrejection": v.attribute_str,
        "onunload": v.attribute_str,
    }


class Br(HtmlElement):
    """
    Line break, e.g. in poem or postal address
    """

    is_empty = True


class Button(HtmlElement):
    """
    Button control
    """

    element_attributes = {
        "command": v.attribute_str,
        "commandfor": v.attribute_str,
        "disabled": v.attribute_bool,
        "form": v.attribute_str,
        "formaction": v.attribute_str,
        "formenctype": {
            "application/x-www-form-urlencoded",
            "multipart/form-data",
            "text/plain",
        },
        "formmethod": {"get", "post", "dialog"},
        "formnovalidate": v.attribute_bool,
        "formtarget": v.attribute_str,
        "name": v.attribute_str,
        "popovertarget": v.attribute_str,
        "popovertargetaction": {"toggle", "show", "hide"},
        "type": {"submit", "reset", "button"},
        "value": v.attribute_str,
    }


class Canvas(HtmlElement):
    """
    Scriptable bitmap canvas
    """

    element_attributes = {
        "height": v.attribute_int_ge_zero,
        "width": v.attribute_int_ge_zero,
    }


class Caption(HtmlElement):
    """
    Table caption
    """


class Cite(HtmlElement):
    """
    Title of a work
    """


class Code(HtmlElement):
    """
    Computer code
    """


class Col(HtmlElement):
    """
    Table column
    """

    is_empty = True
    element_attributes = {"span": v.attribute_int_gt_zero}


class Colgroup(HtmlElement):
    """
    Group of columns in a table
    """

    element_attributes = {"span": v.attribute_int_gt_zero}


class Data(HtmlElement):
    """
    Machine-readable equivalent
    """

    element_attributes = {"value": v.attribute_str}


class Datalist(HtmlElement):
    """
    Container for options for combo box control
    """


class Dd(HtmlElement):
    """
    Content for corresponding dt element(s)
    """


class Del(HtmlElement):
    """
    A removal from the document
    """

    element_attributes = {"cite": v.attribute_str, "datetime": v.attribute_str}


class Details(HtmlElement):
    """
    Disclosure control for hiding details
    """

    element_attributes = {"name": v.attribute_str, "open": v.attribute_bool}


class Dfn(HtmlElement):
    """
    Defining instance
    """


class Dialog(HtmlElement):
    """
    Dialog box or window
    """

    element_attributes = {
        "open": v.attribute_bool,
        "closedby": {"any", "closerequest", "none"},
    }


class Div(HtmlElement):
    """
    Generic flow container, or container for name-value groups in dl elements
    """


class Dl(HtmlElement):
    """
    Association list consisting of zero or more name-value groups
    """


class Dt(HtmlElement):
    """
    Legend for corresponding dd element(s)
    """


class Em(HtmlElement):
    """
    Stress emphasis
    """


class Embed(HtmlElement):
    """
    Plugin
    """

    is_empty = True
    element_attributes = {
        "height": v.attribute_int_ge_zero,
        "src": v.attribute_str,
        "type": v.attribute_str,
        "width": v.attribute_int_ge_zero,
    }
    any_attribute = True


class Fieldset(HtmlElement):
    """
    Group of form controls
    """

    element_attributes = {
        "disabled": v.attribute_bool,
        "form": v.attribute_str,
        "name": v.attribute_str,
    }


class Figcaption(HtmlElement):
    """
    Caption for figure
    """


class Figure(HtmlElement):
    """
    Figure with optional caption
    """


class Footer(HtmlElement):
    """
    Footer for a page or section
    """


class Form(HtmlElement):
    """
    User-submittable form
    """

    element_attributes = {
        "accept-charset": v.attribute_str_literal_ci("utf-8"),
        "action": v.attribute_str,
        "autocomplete": {"on", "off"},
        "enctype": {
            "application/x-www-form-urlencoded",
            "multipart/form-data",
            "text/plain",
        },
        "method": {"get", "post", "dialog"},
        "name": v.attribute_str,
        "novalidate": v.attribute_bool,
        "target": v.attribute_str,
    }


class H1(HtmlElement):
    """
    Heading
    """


class H2(HtmlElement):
    """
    Heading
    """


class H3(HtmlElement):
    """
    Heading
    """


class H4(HtmlElement):
    """
    Heading
    """


class H5(HtmlElement):
    """
    Heading
    """


class H6(HtmlElement):
    """
    Heading
    """


class Head(HtmlElement):
    """
    Container for document metadata
    """


class Header(HtmlElement):
    """
    Introductory or navigational aids for a page or section
    """


class Hgroup(HtmlElement):
    """
    Heading container
    """


class Hr(HtmlElement):
    """
    Thematic break
    """

    is_empty = True


class Html(HtmlElement):
    """
    Root element
    """

    _default_prepend_doctype = True


class I(HtmlElement):
    """
    Alternate voice
    """


class Iframe(HtmlElement):
    """
    Child navigable
    """

    is_empty = True
    element_attributes = {
        "allow": v.attribute_str,
        "allowfullscreen": v.attribute_bool,
        "height": v.attribute_int_ge_zero,
        "loading": {"lazy", "eager"},
        "name": v.attribute_str,
        "referrerpolicy": v.attribute_str,
        "sandbox": v.attribute_unique_set_literal_ci(
            "allow-downloads",
            "allow-forms",
            "allow-modals",
            "allow-orientation-lock",
            "allow-pointer-lock",
            "allow-popups",
            "allow-popups-to-escape-sandbox",
            "allow-presentation",
            "allow-same-origin",
            "allow-scripts",
            "allow-top-navigation",
            "allow-top-navigation-by-user-activation",
            "allow-top-navigation-to-custom-protocols",
        ),
        "src": v.attribute_str,
        "srcdoc": v.attribute_str,
        "width": v.attribute_int_ge_zero,
    }


class Img(HtmlElement):
    """
    Image
    """

    is_empty = True
    element_attributes = {
        "alt": v.attribute_str,
        "controls": v.attribute_bool,
        "crossorigin": {"anonymous", "use-credentials", ""},
        "decoding": {"sync", "async", "auto"},
        "fetchpriority": {"auto", "high", "low"},
        "height": v.attribute_int_ge_zero,
        "ismap": v.attribute_bool,
        "loading": {"lazy", "eager"},
        "referrerpolicy": v.attribute_str,
        "sizes": v.attribute_str,
        "src": v.attribute_str,
        "srcset": v.attribute_str,
        "usemap": v.attribute_str,
        "width": v.attribute_int_ge_zero,
    }


class Input(HtmlElement):
    """
    Form control
    """

    is_empty = True
    element_attributes = {
        "accept": v.attribute_str,
        "alpha": v.attribute_bool,
        "alt": v.attribute_str,
        "autocomplete": v.attribute_str,
        "checked": v.attribute_bool,
        "colorspace": {"limited-srgb", "display-p3"},
        "dirname": v.attribute_str,
        "disabled": v.attribute_bool,
        "form": v.attribute_str,
        "formaction": v.attribute_str,
        "formenctype": {
            "application/x-www-form-urlencoded",
            "multipart/form-data",
            "text/plain",
        },
        "formmethod": {"get", "post", "dialog"},
        "formnovalidate": v.attribute_bool,
        "formtarget": v.attribute_str,
        "height": v.attribute_int_ge_zero,
        "list": v.attribute_str,
        "max": v.attribute_str,
        "maxlength": v.attribute_int_ge_zero,
        "min": v.attribute_str,
        "minlength": v.attribute_int_ge_zero,
        "multiple": v.attribute_bool,
        "name": v.attribute_str,
        "pattern": v.attribute_str,
        "placeholder": v.attribute_str,
        "popovertarget": v.attribute_str,
        "popovertargetaction": {"toggle", "show", "hide"},
        "readonly": v.attribute_bool,
        "required": v.attribute_bool,
        "size": v.attribute_int_gt_zero,
        "src": v.attribute_str,
        "step": v.attribute_any(
            v.attribute_float_gt_zero, v.attribute_str_literal("any")
        ),
        "switch": v.attribute_bool,
        "type": {
            "hidden",
            "text",
            "search",
            "tel",
            "url",
            "email",
            "password",
            "date",
            "month",
            "week",
            "time",
            "datetime-local",
            "number",
            "range",
            "color",
            "checkbox",
            "radio",
            "file",
            "submit",
            "image",
            "reset",
            "button",
        },
        "value": v.attribute_str,
        "width": v.attribute_int_ge_zero,
    }


class Ins(HtmlElement):
    """
    An addition to the document
    """

    element_attributes = {"cite": v.attribute_str, "datetime": v.attribute_str}


class Kbd(HtmlElement):
    """
    User input
    """


class Label(HtmlElement):
    """
    Caption for a form control
    """

    element_attributes = {"for": v.attribute_str}


class Legend(HtmlElement):
    """
    Caption for fieldset
    """


class Li(HtmlElement):
    """
    List item
    """

    element_attributes = {"value": v.attribute_int}


class Link(HtmlElement):
    """
    Link metadata
    """

    is_empty = True
    element_attributes = {
        "as": v.attribute_str,
        "blocking": v.attribute_unique_set,
        "color": v.attribute_str,
        "crossorigin": {"anonymous", "use-credentials", ""},
        "disabled": v.attribute_bool,
        "fetchpriority": {"auto", "high", "low"},
        "href": v.attribute_str,
        "hreflang": v.attribute_str,
        "imagesizes": v.attribute_str,
        "imagesrcset": v.attribute_str,
        "integrity": v.attribute_str,
        "media": v.attribute_str,
        "referrerpolicy": v.attribute_str,
        "rel": v.attribute_unique_set,
        "sizes": v.attribute_str,
        "type": v.attribute_str,
    }


class Main(HtmlElement):
    """
    Container for the dominant contents of the document
    """


class Map(HtmlElement):
    """
    Image map
    """

    element_attributes = {"name": v.attribute_str}


class Mark(HtmlElement):
    """
    Highlight
    """


class Menu(HtmlElement):
    """
    Menu of commands
    """


class Meta(HtmlElement):
    """
    Text metadata
    """

    is_empty = True
    element_attributes = {
        "charset": {"utf-8"},
        "content": v.attribute_str,
        "http-equiv": {
            "content-type",
            "default-style",
            "refresh",
            "x-ua-compatible",
            "content-security-policy",
        },
        "media": v.attribute_str,
        "name": v.attribute_str,
    }


class Meter(HtmlElement):
    """
    Gauge
    """

    element_attributes = {
        "high": v.attribute_float,
        "low": v.attribute_float,
        "max": v.attribute_float,
        "min": v.attribute_float,
        "optimum": v.attribute_float,
        "value": v.attribute_float,
    }


class Nav(HtmlElement):
    """
    Section with navigational links
    """


class Noscript(HtmlElement):
    """
    Fallback content for script
    """


class Object(HtmlElement):
    """
    Image, child navigable, or plugin
    """

    element_attributes = {
        "data": v.attribute_str,
        "form": v.attribute_str,
        "height": v.attribute_int_ge_zero,
        "name": v.attribute_str,
        "type": v.attribute_str,
        "width": v.attribute_int_ge_zero,
    }


class Ol(HtmlElement):
    """
    Ordered list
    """

    element_attributes = {
        "reversed": v.attribute_bool,
        "start": v.attribute_int,
        "type": {"1", "a", "A", "i", "I"},
    }


class Optgroup(HtmlElement):
    """
    Group of options in a list box
    """

    element_attributes = {"disabled": v.attribute_bool, "label": v.attribute_str}


class Option(HtmlElement):
    """
    Option in a list box or combo box control
    """

    element_attributes = {
        "disabled": v.attribute_bool,
        "label": v.attribute_str,
        "selected": v.attribute_bool,
        "value": v.attribute_str,
    }


class Output(HtmlElement):
    """
    Calculated output value
    """

    element_attributes = {
        "for": v.attribute_unique_set,
        "form": v.attribute_str,
        "name": v.attribute_str,
    }


class P(HtmlElement):
    """
    Paragraph
    """


class Picture(HtmlElement):
    """
    Image
    """


class Pre(HtmlElement):
    """
    Block of preformatted text
    """


class Progress(HtmlElement):
    """
    Progress bar
    """

    element_attributes = {"max": v.attribute_float, "value": v.attribute_float}


class Q(HtmlElement):
    """
    Quotation
    """

    element_attributes = {"cite": v.attribute_str}


class Rp(HtmlElement):
    """
    Parenthesis for ruby annotation text
    """


class Rt(HtmlElement):
    """
    Ruby annotation text
    """


class Ruby(HtmlElement):
    """
    Ruby annotation(s)
    """


class S(HtmlElement):
    """
    Inaccurate text
    """


class Samp(HtmlElement):
    """
    Computer output
    """


class Script(HtmlElement):
    """
    Embedded script
    """

    element_attributes = {
        "async": v.attribute_bool,
        "blocking": v.attribute_unique_set,
        "crossorigin": {"anonymous", "use-credentials", ""},
        "defer": v.attribute_bool,
        "fetchpriority": {"auto", "high", "low"},
        "integrity": v.attribute_str,
        "nomodule": v.attribute_bool,
        "referrerpolicy": v.attribute_str,
        "src": v.attribute_str,
        "type": v.attribute_str,
    }


class Search(HtmlElement):
    """
    Container for search controls
    """


class Section(HtmlElement):
    """
    Generic document or application section
    """


class Select(HtmlElement):
    """
    List box control
    """

    element_attributes = {
        "autocomplete": v.attribute_str,
        "disabled": v.attribute_bool,
        "form": v.attribute_str,
        "multiple": v.attribute_bool,
        "name": v.attribute_str,
        "required": v.attribute_bool,
        "size": v.attribute_int_gt_zero,
    }


class Selectedcontent(HtmlElement):
    """
    Mirrors content from an option
    """

    is_empty = True


class Slot(HtmlElement):
    """
    Shadow tree slot
    """

    element_attributes = {"name": v.attribute_str}


class Small(HtmlElement):
    """
    Side comment
    """


class Source(HtmlElement):
    """
    Image source for img or media source for video or audio
    """

    is_empty = True
    element_attributes = {
        "height": v.attribute_int_ge_zero,
        "media": v.attribute_str,
        "sizes": v.attribute_str,
        "src": v.attribute_str,
        "srcset": v.attribute_str,
        "type": v.attribute_str,
        "width": v.attribute_int_ge_zero,
    }


class Span(HtmlElement):
    """
    Generic phrasing container
    """


class Strong(HtmlElement):
    """
    Importance
    """


class Style(HtmlElement):
    """
    Embedded styling information
    """

    element_attributes = {"blocking": v.attribute_unique_set, "media": v.attribute_str}


class Sub(HtmlElement):
    """
    Subscript
    """


class Summary(HtmlElement):
    """
    Caption for details
    """


class Sup(HtmlElement):
    """
    Superscript
    """


class Table(HtmlElement):
    """
    Table
    """


class Tbody(HtmlElement):
    """
    Group of rows in a table
    """


class Td(HtmlElement):
    """
    Table cell
    """

    element_attributes = {
        "colspan": v.attribute_int_gt_zero,
        "headers": v.attribute_unique_set,
        "rowspan": v.attribute_int_ge_zero,
    }


class Template(HtmlElement):
    """
    Template
    """

    is_empty = True
    element_attributes = {
        "for": v.attribute_str,
        "shadowrootclonable": v.attribute_bool,
        "shadowrootcustomelementregistry": v.attribute_bool,
        "shadowrootdelegatesfocus": v.attribute_bool,
        "shadowrootmode": {"open", "closed"},
        "shadowrootserializable": v.attribute_bool,
        "shadowrootslotassignment": {"named", "manual"},
    }


class Textarea(HtmlElement):
    """
    Multiline text controls
    """

    element_attributes = {
        "autocomplete": v.attribute_str,
        "cols": v.attribute_int_gt_zero,
        "dirname": v.attribute_str,
        "disabled": v.attribute_bool,
        "form": v.attribute_str,
        "maxlength": v.attribute_int_ge_zero,
        "minlength": v.attribute_int_ge_zero,
        "name": v.attribute_str,
        "placeholder": v.attribute_str,
        "readonly": v.attribute_bool,
        "required": v.attribute_bool,
        "rows": v.attribute_int_gt_zero,
        "wrap": {"soft", "hard"},
    }


class Tfoot(HtmlElement):
    """
    Group of footer rows in a table
    """


class Th(HtmlElement):
    """
    Table header cell
    """

    element_attributes = {
        "abbr": v.attribute_str,
        "colspan": v.attribute_int_gt_zero,
        "headers": v.attribute_unique_set,
        "rowspan": v.attribute_int_ge_zero,
        "scope": {"row", "col", "rowgroup", "colgroup"},
    }


class Thead(HtmlElement):
    """
    Group of heading rows in a table
    """


class Time(HtmlElement):
    """
    Machine-readable equivalent of date- or time-related data
    """

    element_attributes = {"datetime": v.attribute_str}


class Title(HtmlElement):
    """
    Document title
    """


class Tr(HtmlElement):
    """
    Table row
    """


class Track(HtmlElement):
    """
    Timed text track
    """

    is_empty = True
    element_attributes = {
        "default": v.attribute_bool,
        "kind": {"subtitles", "captions", "descriptions", "chapters", "metadata"},
        "label": v.attribute_str,
        "src": v.attribute_str,
        "srclang": v.attribute_str,
    }


class U(HtmlElement):
    """
    Unarticulated annotation
    """


class Ul(HtmlElement):
    """
    List
    """


class Var(HtmlElement):
    """
    Variable
    """


class Video(HtmlElement):
    """
    Video player
    """

    element_attributes = {
        "autoplay": v.attribute_bool,
        "controls": v.attribute_bool,
        "crossorigin": {"anonymous", "use-credentials", ""},
        "height": v.attribute_int_ge_zero,
        "loading": {"lazy", "eager"},
        "loop": v.attribute_bool,
        "muted": v.attribute_bool,
        "playsinline": v.attribute_bool,
        "poster": v.attribute_str,
        "preload": {"none", "metadata", "auto", ""},
        "src": v.attribute_str,
        "width": v.attribute_int_ge_zero,
    }


class Wbr(HtmlElement):
    """
    Line breaking opportunity
    """

    is_empty = True
