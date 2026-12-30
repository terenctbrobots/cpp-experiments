cmake_minimum_required(VERSION 3.20)
project(vulkan_simple LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRE ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

find_package(vulkan-headers CONFIG QUIET)
find_package(VulkanUtilityLibraries QUIET)
find_package(VulkanMemoryAllocator CONFIG REQUIRED)
find_package(Vulkan REQUIRED)
find_package(spdlog REQUIRED)
find_package(vk-bootstrap CONFIG REQUIRED)
find_package(fmt CONFIG REQUIRED)
find_package(glm CONFIG REQUIRED)
find_package(SDL2 REQUIRED CONFIG)

add_executable(vulkan_simple
    src/main.cpp
    src/vk_engine.cpp
    src/vk_initializers.cpp
    )

target_include_directories(vulkan_simple PUBLIC src/include)

if(TARGET vulkan-headers::vulkan-headers)
    target_link_libraries(vulkan_simple PRIVATE
    vulkan-headers::vulkan-headers
    Vulkan::UtilityHeaders
    Vulkan::Vulkan
    GPUOpen::VulkanMemoryAllocator
    vk-bootstrap::vk-bootstrap
    SDL2::SDL2
    glm::glm
    fmt::fmt
    spdlog::spdlog
)
else()
    target_link_libraries(vulkan_simple PRIVATE
    glfw
    Vulkan::Vulkan
    spdlog::spdlog
)
endif()
