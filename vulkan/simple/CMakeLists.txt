cmake_minimum_required(VERSION 3.20)
project(vulkan_simple LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(glfw3 CONFIG REQUIRED)
find_package(vulkan-headers CONFIG QUIET)
find_package(VulkanUtilityLibraries QUIET)
find_package(Vulkan REQUIRED)
find_package(spdlog REQUIRED)
find_package(vk-bootstrap CONFIG REQUIRED)

add_executable(vulkan_simple
    src/main.cpp
    )

target_include_directories(vulkan_simple PUBLIC src/include)

if(TARGET vulkan-headers::vulkan-headers)
    target_link_libraries(vulkan_simple PRIVATE
    glfw
    vulkan-headers::vulkan-headers
    Vulkan::UtilityHeaders
    Vulkan::Vulkan
    vk-bootstrap::vk-bootstrap
    spdlog::spdlog
)
else()
    target_link_libraries(vulkan_simple PRIVATE
    glfw
    Vulkan::Vulkan
    spdlog::spdlog
)
endif()
