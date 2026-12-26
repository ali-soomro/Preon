; Written for this editor. Where two patterns match the same text, the later one wins.
(comment) @comment
[(string_literal) (raw_string_literal) (char_literal) (system_lib_string)] @string
(escape_sequence) @escape
(number_literal) @number
[(true) (false) (null) (this)] @constant
[(primitive_type) (type_identifier) (sized_type_specifier) (auto) (namespace_identifier)] @type
[(storage_class_specifier) (type_qualifier) (virtual_specifier)] @keyword
(field_identifier) @property

(call_expression function: (identifier) @function)
(call_expression function: (field_expression field: (field_identifier) @function))
(call_expression function: (qualified_identifier name: (identifier) @function))
(template_function name: (identifier) @function)
(function_declarator declarator: (identifier) @function)
(function_declarator declarator: (field_identifier) @function)
(function_declarator declarator: (qualified_identifier name: (identifier) @function))

(preproc_directive) @keyword
(preproc_def name: (identifier) @constant)
(preproc_function_def name: (identifier) @function)
["#include" "#define" "#if" "#ifdef" "#ifndef" "#else" "#elif" "#endif"] @keyword
["break" "case" "catch" "class" "co_await" "co_return" "co_yield" "concept" "continue" "default"
 "delete" "do" "else" "enum" "explicit" "extern" "for" "friend" "goto" "if" "inline" "namespace"
 "new" "noexcept" "operator" "private" "protected" "public" "requires" "return" "sizeof" "static"
 "static_assert" "struct" "switch" "template" "throw" "try" "typedef" "typename" "union" "using"
 "virtual" "while"] @keyword
["=" "==" "!=" "<=" ">=" "+" "-" "*" "/" "%" "&&" "||" "!" "&" "|" "^" "~" "<<" ">>" "++" "--"
 "+=" "-=" "*=" "/=" "->" "?"] @operator
