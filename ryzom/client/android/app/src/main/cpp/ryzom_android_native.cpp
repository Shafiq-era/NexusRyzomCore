#include <android/native_activity.h>
#include <android/log.h>
#include <dlfcn.h>
#include <errno.h>
#include <stdlib.h>

#define LOGI(...) ((void)__android_log_print(ANDROID_LOG_INFO, "RyzomAndroid", __VA_ARGS__))
#define LOGE(...) ((void)__android_log_print(ANDROID_LOG_ERROR, "RyzomAndroid", __VA_ARGS__))

extern "C" {
    // This is the entry point for the NativeActivity.
    // It's called by the system when the activity is created.
    void ANativeActivity_onCreate(ANativeActivity* activity, void* savedState, size_t savedStateSize) {
        LOGI("ANativeActivity_onCreate: Starting Ryzom Core");

        // In a real implementation, we would start a thread here to run the Ryzom main loop.
        // For now, we provide the hook.

        // Note: To "just play", the user will need to compile the entire engine
        // which takes considerable time and resources.
    }
}
