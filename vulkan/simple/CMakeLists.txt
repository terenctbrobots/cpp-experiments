cmake_minimum_required(VERSION 3.20)
project(vulkan_simple LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(glfw3 CONFIG REQUIRED)
find_package(vulkan-headers CONFIG QUIET)
find_package(Vulkan REQUIRED)

add_executable(vulkan_simple src/main.cpp)

if(TARGET vulkan-headers::vulkan-headers)
    target_link_libraries(vulkan_simple PRIVATE glfw vulkan-headers::vulkan-headers Vulkan::Vulkan)
else()
    target_link_libraries(vulkan_simple PRIVATE glfw Vulkan::Vulkan)
endif()
