// Used while the editor runs your tests, in place of the system's <assert.h>.
// It works the same, but also reports both sides of a failed comparison.
#if !defined(__cplusplus) || __cplusplus < 202002L
#include_next <assert.h>
#else
#ifndef EDITOR_TEST_ASSERT_H
#define EDITOR_TEST_ASSERT_H
#include <cstdio>
#include <cstdlib>
#include <iostream>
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
    } else if constexpr (std::is_pointer_v<std::decay_t<T>> && std::is_convertible_v<T, std::string_view>) {
        const char* text = value;
        return text ? '"' + std::string(text) + '"' : "nullptr";
    } else if constexpr (std::is_convertible_v<T, std::string_view>) {
        return '"' + std::string(std::string_view(value)) + '"';
    } else if constexpr (std::is_pointer_v<T>) {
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

template <class T> std::string show_at(const void* value) { return show(*static_cast<const T*>(value)); }
template <class T> const void* place(const T& value) {
    return const_cast<const void*>(static_cast<const volatile void*>(std::addressof(value)));
}

inline constexpr std::nullptr_t null = nullptr;

template <class L> struct Left {
    const L& value;

    template <class R> bool keep(bool ok, const R& other) const {
        if constexpr (!std::is_function_v<L> && !std::is_function_v<R>) {
            if (!ok) { left = place(value); right = place(other); show_left = show_at<L>; show_right = show_at<R>; }
        }
        return ok;
    }
    // The && at the end makes these a better match than comparisons that accept anything,
    // such as those of std::optional.
    // `pointer == NULL` and `pointer == 0` are only allowed with the literal itself.
#define EDITOR_TEST_COMPARE(op) \
    template <class R> bool operator op(R&& other) && { \
        if constexpr (std::is_pointer_v<L> && std::is_integral_v<std::remove_cvref_t<R>>) return keep(value op static_cast<L>(nullptr), null); \
        else EDITOR_TEST_PLAIN(op) \
    }
    // The result of <=> can only be compared with the literal 0.
#define EDITOR_TEST_PLAIN(op) \
        if constexpr (!requires { value op other; } && std::is_integral_v<std::remove_cvref_t<R>>) return keep(value op 0, other); \
        else return keep(static_cast<bool>(value op other), other);
    EDITOR_TEST_COMPARE(==)
    EDITOR_TEST_COMPARE(!=)
#undef EDITOR_TEST_COMPARE
#define EDITOR_TEST_COMPARE(op) \
    template <class R> bool operator op(R&& other) && { EDITOR_TEST_PLAIN(op) }
    EDITOR_TEST_COMPARE(<)
    EDITOR_TEST_COMPARE(>)
    EDITOR_TEST_COMPARE(<=)
    EDITOR_TEST_COMPARE(>=)
#undef EDITOR_TEST_COMPARE
#undef EDITOR_TEST_PLAIN
    // These bind less tightly than a comparison, so they see this instead of the value.
    template <class R> decltype(auto) operator&(R&& other) && { return value & std::forward<R>(other); }
    template <class R> decltype(auto) operator|(R&& other) && { return value | std::forward<R>(other); }
    template <class R> decltype(auto) operator^(R&& other) && { return value ^ std::forward<R>(other); }
    explicit operator bool() const { return static_cast<bool>(value); }
};

struct Start {
    template <class L> Left<L> operator<=(const L& value) const { return {value}; }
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
    report(std::string("assert(") + expression + ") is false", file, line);
    std::_Exit(1);
}

inline bool begin() { show_left = nullptr; return true; }

}  // namespace editor_test
#endif

#undef assert
#define assert(...) \
    ((::editor_test::begin() && static_cast<bool>(::editor_test::Start{} <= __VA_ARGS__)) \
         ? (void)0 : ::editor_test::fail(#__VA_ARGS__, __FILE__, __LINE__))
#endif
