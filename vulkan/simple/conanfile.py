from conan import ConanFile
from conan.tools.cmake import CMake, cmake_layout


class VulkanAppConan(ConanFile):
    name = "vulkan_app"
    version = "0.1.0"
    settings = "os", "compiler", "build_type", "arch"
    generators = "CMakeDeps", "CMakeToolchain"

    def requirements(self):
        self.requires("vk-bootstrap/1.4.350")
        self.requires("glm/1.0.3")
        self.requires("vulkan-headers/1.4.350.0")
        self.requires("vulkan-utility-libraries/1.4.350.0")
        self.requires("vulkan-memory-allocator/3.3.0")
        self.requires("sdl/[~2.32]")
        self.requires("stb/cci.20261021")
        self.requires("spdlog/1.17.0")
        self.requires("fastgltf/1.0.3")
        self.requires("imgui/1.93.1")
        self.requires("fmt/12.1.0")

    def layout(self):
        cmake_layout(self)

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()
