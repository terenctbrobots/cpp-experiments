#pragma once

#define GLFW_INCLUDE_VULKAN

#include <GLFW/glfw3.h>
#include <vulkan/vulkan.h>

class App
{
    public:
    App() = default;

    bool Setup();
    bool Shutdown();

    GLFWwindow* GetWindow()
    {
        return m_Window;
    }

    private:
    GLFWwindow* m_Window;
    VkInstance m_Instance;
};
