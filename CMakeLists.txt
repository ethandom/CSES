cmake_minimum_required(VERSION 4.3)
project(CSES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS ON)   # gnu++20, so GCC extensions like __int128 and pbds work

# Warnings on every build: catch shadowed variables, int overflow from narrowing, etc.
add_compile_options(-Wall -Wextra -Wshadow -Wconversion -Wno-sign-conversion -Wfloat-equal)

# Lets you write  #ifdef LOCAL  ...debug prints...  #endif  and submit the same file.
add_compile_definitions(LOCAL)

# --- Debug profile (CLion default): catches bugs instead of running fast ---
#   _GLIBCXX_DEBUG / _GLIBCXX_DEBUG_PEDANTIC : bounds-checked vector/string/map, checked iterators (libstdc++)
#   _GLIBCXX_ASSERTIONS                     : cheap STL precondition checks
#   -fsanitize=address,undefined            : out-of-bounds, use-after-free, signed overflow, bad shifts
#   -fno-omit-frame-pointer -g              : readable stack traces in the debugger / sanitizer output
add_compile_options(
        "$<$<CONFIG:Debug>:-O0;-g;-fno-omit-frame-pointer>"
        "$<$<CONFIG:Debug>:-D_GLIBCXX_DEBUG;-D_GLIBCXX_DEBUG_PEDANTIC;-D_GLIBCXX_ASSERTIONS>"
)
if(APPLE AND CMAKE_CXX_COMPILER_ID STREQUAL "GNU")
    # Homebrew GCC on macOS doesn't ship working sanitizers; -ftrapv still crashes on signed int overflow.
    add_compile_options("$<$<CONFIG:Debug>:-ftrapv>")
elseif(NOT WIN32)   # MinGW on Windows doesn't support the sanitizers either
    add_compile_options("$<$<CONFIG:Debug>:-fsanitize=address,undefined>")
    add_link_options("$<$<CONFIG:Debug>:-fsanitize=address,undefined>")
endif()

# --- Release profile: matches the CSES judge (g++ -std=c++20 -O2 -Wall) for timing ---
add_compile_options("$<$<CONFIG:Release>:-O2>")

# Windows' default 1 MB stack crashes deep-recursion DFS that passes on the judge; raise it to 256 MB.
if(WIN32)
    add_link_options(-Wl,--stack,268435456)
endif()

# Every <Section>/<problem>/main.cpp (e.g. IntroductoryProblems/weird-algorithm/main.cpp)
# becomes its own run target, named after the problem folder.
# After adding a new problem folder: Tools > CMake > Reload CMake Project.
file(GLOB PROBLEM_DIRS LIST_DIRECTORIES true "${CMAKE_SOURCE_DIR}/*/*")
foreach(dir ${PROBLEM_DIRS})
    if(EXISTS "${dir}/main.cpp")
        get_filename_component(name "${dir}" NAME)
        add_executable(${name} "${dir}/main.cpp"
                IntroductoryProblems/missing-number/main.cpp
                IntroductoryProblems/repetitions/main.cpp
                IntroductoryProblems/increasing-array/main.cpp
                IntroductoryProblems/permutations/main.cpp
                IntroductoryProblems/number-spiral/main.cpp
                IntroductoryProblems/two-knights/main.cpp
                IntroductoryProblems/two-sets/main.cpp
                IntroductoryProblems/bit-strings/main.cpp
                IntroductoryProblems/trailing-zeros/main.cpp)
    endif()
endforeach()
