
#define GLFW_INCLUDE_VULKAN
#include "app.h"

#include <GLFW/glfw3.h>
#include <cstdlib>
#include <vulkan/vulkan.h>

int main()
{
    App app;

    app.Setup();

    while (!glfwWindowShouldClose(app.GetWindow()))
    {
        glfwPollEvents();
    }

    app.Shutdown();

    return EXIT_SUCCESS;
}
