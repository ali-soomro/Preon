// Used while the editor runs your tests, in place of the system's <assert.h>.
// It works the same, but also reports both sides of a failed comparison.
#if !defined(__cplusplus) || __cplusplus < 202002L
// Tests have to fail even if the project turns assertions off.
// But a program does what the project says.
#ifdef EDITOR_TEST_RUN
#pragma push_macro("NDEBUG")
#undef NDEBUG
#include_next <assert.h>
#pragma pop_macro("NDEBUG")
#else
#include_next <assert.h>
#endif
#else
#ifndef EDITOR_TEST_ASSERT_H
#define EDITOR_TEST_ASSERT_H
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <memory>
#include <sstream>
#include <string>
#include <string_view>
#include <tuple>
#include <type_traits>
#include <utility>

namespace editor_test {

template <class T> std::string show(const T& value);

template <class T, std::size_t... I> std::string show_parts(const T& value, std::index_sequence<I...>) {
    std::string out = "(";
    ((out += (I ? ", " : "") + show(std::get<I>(value))), ...);
    return out + ")";
}

template <class T> std::string show(const T& value) {
    using std::begin, std::end;
    if constexpr (std::is_same_v<T, bool>) {
        return value ? "true" : "false";
    } else if constexpr (std::is_same_v<T, std::nullptr_t>) {
        return "nullptr";
    } else if constexpr (std::is_same_v<T, char>) {
        return std::string("'") + value + "'";
    } else if constexpr (std::is_floating_point_v<T>) {
        // As few digits as it takes to tell it apart from every other number.
        char text[64];
        for (int digits = 6;; digits++) {
            std::snprintf(text, sizeof text, "%.*Lg", digits, static_cast<long double>(value));
            if (digits >= std::numeric_limits<T>::max_digits10 || static_cast<T>(std::strtold(text, nullptr)) == value) return text;
        }
    } else if constexpr (std::is_array_v<T> && std::is_convertible_v<T, std::string_view>) {
        // It may not end with a zero.
        std::string_view text(value, std::extent_v<T>);
        return '"' + std::string(text.substr(0, text.find('\0'))) + '"';
    } else if constexpr (std::is_convertible_v<T, std::string_view> && !std::is_pointer_v<T>) {
        return '"' + std::string(std::string_view(value)) + '"';
    } else if constexpr (std::is_pointer_v<T>) {
        // Also for text: nobody knows where it ends, or whether it's still there.
        if (!value) return "nullptr";
        std::ostringstream out;
        out << (const void*)value;
        return out.str();
    } else if constexpr (requires(std::ostream& out) { out << value; }) {
        std::ostringstream out;
        out << value;
        return out.str();
    } else if constexpr (requires { begin(value); end(value); }) {
        std::string out = "[";
        int count = 0;
        for (const auto& item : value) {
            if (count == 200) { out += ", …"; break; }
            out += (count++ ? ", " : "") + show(static_cast<const std::decay_t<decltype(item)>&>(item));
        }
        return out + "]";
    } else if constexpr (requires { value.has_value(); *value; }) {
        return value ? show(*value) : "nothing";
    } else if constexpr (requires { std::tuple_size<T>::value; }) {
        return show_parts(value, std::make_index_sequence<std::tuple_size_v<T>>());
    } else {
        return "(can't be shown)";
    }
}

// The last comparison that was false. It's only turned into text if the whole assertion fails,
// which is before the values it points to are gone.
inline const void* left = nullptr;
inline const void* right = nullptr;
inline std::string (*show_left)(const void*) = nullptr;
inline std::string (*show_right)(const void*) = nullptr;

template <class T> inline constexpr bool is_text = std::is_convertible_v<T, std::string_view> && !std::is_pointer_v<std::decay_t<T>> && !std::is_null_pointer_v<T>;

/// Shows one side, knowing what it was compared with.
template <class T, class Other> std::string show_at(const void* at) {
    const T& value = *static_cast<const T*>(at);
    if constexpr (std::is_pointer_v<T> && std::is_convertible_v<T, std::string_view> && is_text<Other>) {
        // The comparison has just read it as text, so that's safe.
        return show(std::string_view(value));
    } else if constexpr (std::is_same_v<std::remove_cv_t<T>, float> && !std::is_same_v<std::remove_cv_t<Other>, float>) {
        // 0.1f and 0.1 are different numbers.
        return show(static_cast<double>(value));
    } else {
        return show(value);
    }
}
template <class T> const void* place(const T& value) {
    return const_cast<const void*>(static_cast<const volatile void*>(std::addressof(value)));
}

inline constexpr std::nullptr_t null = nullptr;

// What to say if it fails, from assert(condition, "text").
inline std::string note;

template <class T> inline constexpr bool is_number = std::is_arithmetic_v<std::remove_cvref_t<T>> || std::is_enum_v<std::remove_cvref_t<T>>;

// A function, so a comma that isn't inside anything can't make the condition disappear. It takes
// `const T&` because a bit-field, as in `a ? flags.b : flags.c`, can't be passed in another way.
template <class T> constexpr bool holds(const T& condition) {
    if constexpr (requires { static_cast<bool>(condition); }) return static_cast<bool>(condition);
    else return static_cast<bool>(const_cast<T&>(condition));
}

// Without the const that `const T&` adds, for an operator that was written without it.
template <class T> constexpr T& unlocked(const T& value) { return const_cast<T&>(value); }

// As it was: something that can change, or a temporary. A number may have been either.
template <class R, class T> constexpr decltype(auto) given(T& value) {
    if constexpr (std::is_lvalue_reference_v<R> || is_number<T>) return (value);
    else return std::move(value);
}

template <class L, bool Temporary = false> struct Left {
    const L& value;

    // As it was: something that can change, or a temporary.
    constexpr decltype(auto) mine() const {
        if constexpr (std::is_function_v<L>) return (value);
        else if constexpr (Temporary) return std::move(const_cast<L&>(value));
        else return const_cast<L&>(value);
    }

    template <class R> constexpr bool keep(bool ok, const R& other) const {
        if constexpr (!std::is_function_v<L> && !std::is_function_v<R>) {
            if (!ok && !std::is_constant_evaluated()) { left = place(value); right = place(other); show_left = show_at<L, R>; show_right = show_at<R, L>; }
        }
        return ok;
    }
    // The && at the end makes these a better match than comparisons that accept anything,
    // such as those of std::optional.
    // `pointer == NULL` and `pointer == 0` are only allowed with the literal itself.
    // A number is taken by `const R&`, because a bit-field can't be passed in another way.
#define EDITOR_TEST_COMPARE(op) \
    EDITOR_TEST_BOTH(op, const R&, is_number<R>) \
    EDITOR_TEST_BOTH(op, R&&, !is_number<R>)
#define EDITOR_TEST_BOTH(op, Other, when) \
    template <class R> requires(when) constexpr bool operator op(Other other) && { \
        if constexpr (std::is_pointer_v<L> && std::is_integral_v<std::remove_cvref_t<R>>) return keep(value op static_cast<L>(nullptr), null); \
        else EDITOR_TEST_PLAIN(op) \
    }
    // The result of <=> can only be compared with the literal 0. And an operator may have been
    // written without const, for either side, or only for something that can be moved. What a class
    // does itself comes first, because without that it can still compare as something else: as a
    // bool, if it converts to that. A const L stays const.
#define EDITOR_TEST_TRY(op, mine, yours) \
        if constexpr (!requires { value op other; } && requires { mine op yours; }) return keep(static_cast<bool>(mine op yours), other); else
#define EDITOR_TEST_PLAIN(op) \
        if constexpr (std::is_class_v<L> && is_number<R> && !requires { mine().operator op(given<R>(other)); } && requires { mine().operator op(unlocked(other)); }) return keep(static_cast<bool>(mine().operator op(unlocked(other))), other); else \
        if constexpr (std::is_class_v<L> && requires { mine() op given<R>(other); }) return keep(static_cast<bool>(mine() op given<R>(other)), other); else \
        if constexpr (!std::is_class_v<L> && !is_number<R> && requires { value op given<R>(other); }) return keep(static_cast<bool>(value op given<R>(other)), other); else \
        EDITOR_TEST_TRY(op, const_cast<L&>(value), other) \
        EDITOR_TEST_TRY(op, value, unlocked(other)) \
        EDITOR_TEST_TRY(op, const_cast<L&>(value), unlocked(other)) \
        EDITOR_TEST_TRY(op, value, std::move(unlocked(other))) \
        EDITOR_TEST_TRY(op, const_cast<L&>(value), std::move(unlocked(other))) \
        EDITOR_TEST_TRY(op, mine(), other) \
        EDITOR_TEST_TRY(op, mine(), unlocked(other)) \
        EDITOR_TEST_TRY(op, mine(), std::move(unlocked(other))) \
        if constexpr (!requires { value op other; } && std::is_integral_v<std::remove_cvref_t<R>>) return keep(value op 0, other); \
        else if constexpr (!requires { value op other; } && std::is_integral_v<std::remove_cvref_t<L>>) return keep(0 op other, other); \
        else return keep(static_cast<bool>(value op other), other);
    EDITOR_TEST_COMPARE(==)
    EDITOR_TEST_COMPARE(!=)
#undef EDITOR_TEST_BOTH
#define EDITOR_TEST_BOTH(op, Other, when) \
    template <class R> requires(when) constexpr bool operator op(Other other) && { EDITOR_TEST_PLAIN(op) }
    EDITOR_TEST_COMPARE(<)
    EDITOR_TEST_COMPARE(>)
    EDITOR_TEST_COMPARE(<=)
    EDITOR_TEST_COMPARE(>=)
#undef EDITOR_TEST_COMPARE
#undef EDITOR_TEST_BOTH
#undef EDITOR_TEST_PLAIN
#undef EDITOR_TEST_TRY
    // These bind less tightly than a comparison, so they see this instead of the value.
#define EDITOR_TEST_BITS(op) \
    template <class R> requires(is_number<R>) constexpr decltype(auto) operator op(const R& other) && { \
        if constexpr (std::is_class_v<L> && !requires { mine().operator op(other); } && requires { mine().operator op(unlocked(other)); }) return mine().operator op(unlocked(other)); \
        else if constexpr (!std::is_class_v<L> && requires { value op other; }) return value op other; \
        else if constexpr (requires { mine() op other; }) return mine() op other; \
        else if constexpr (requires { value op unlocked(other); }) return value op unlocked(other); \
        else return const_cast<L&>(value) op unlocked(other); \
    } \
    template <class R> requires(!is_number<R>) constexpr decltype(auto) operator op(R&& other) && { \
        if constexpr (!std::is_class_v<L> && requires { value op std::forward<R>(other); }) return value op std::forward<R>(other); \
        else return mine() op std::forward<R>(other); \
    }
    EDITOR_TEST_BITS(&)
    EDITOR_TEST_BITS(|)
    EDITOR_TEST_BITS(^)
#undef EDITOR_TEST_BITS
    constexpr explicit operator bool() const {
        if constexpr (Temporary && requires { static_cast<bool>(std::move(const_cast<L&>(value))); }) return static_cast<bool>(std::move(const_cast<L&>(value)));
        else if constexpr (std::is_class_v<L> && requires { static_cast<bool>(const_cast<L&>(value)); }) return static_cast<bool>(const_cast<L&>(value));
        else return holds(value);
    }
};

struct Start {
    template <class L> requires(!std::is_class_v<L>) constexpr Left<L> operator<=(const L& value) const { return {value}; }
    // Whether an object is const can matter. It can't be a bit-field.
    template <class L> requires(std::is_class_v<std::remove_reference_t<L>>) constexpr Left<std::remove_reference_t<L>, !std::is_lvalue_reference_v<L>> operator<=(L&& value) const { return {value}; }
};

inline std::string json(std::string_view text) {
    std::string out = "\"";
    for (unsigned char c : text.substr(0, 2000)) {
        if (c == '"' || c == '\\') (out += '\\') += c;
        else if (c < 32) { char code[8]; std::snprintf(code, sizeof code, "\\u%04x", c); out += code; }
        else out += c;
    }
    return out + "\"";
}

inline void report(std::string_view message, const char* file, int line) {
    std::cout.flush();
    std::fflush(stdout);
    const char* marker = std::getenv("EDITOR_TEST_MARKER");
    std::string out = std::string("\n") + (marker ? marker : "") + "{\"event\":\"problem\",\"message\":" + json(message);
    if (file) out += ",\"file\":" + json(file) + ",\"line\":" + std::to_string(line);
    if (show_left) out += ",\"left\":" + json(show_left(left)) + ",\"right\":" + json(show_right(right));
    out += "}\n";
    std::fwrite(out.data(), 1, out.size(), stdout);
    std::fflush(stdout);
}

[[noreturn]] inline void fail(const char* expression, const char* file, int line) {
    report(note.empty() ? std::string("assert(") + expression + ") is false" : note, file, line);
    std::_Exit(1);
}

constexpr bool begin() {
    if (!std::is_constant_evaluated()) { show_left = nullptr; note.clear(); }
    return true;
}

template <class T> constexpr bool holds(const T& condition, std::string_view text) {
    bool ok = holds(condition);
    if (!ok && !std::is_constant_evaluated()) note = text;
    return ok;
}

}  // namespace editor_test
#endif

#undef assert
#if defined(NDEBUG) && !defined(EDITOR_TEST_RUN)
#define assert(...) ((void)0)
#else
#define assert(...) \
    ((::editor_test::begin() && ::editor_test::holds(::editor_test::Start{} <= __VA_ARGS__)) \
         ? (void)0 : ::editor_test::fail(#__VA_ARGS__, __FILE__, __LINE__))
#endif
#endif
