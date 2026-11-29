#pragma once
#include <array>
#include <filesystem>
#include <string>
#include <string_view>

namespace cycode::reader {
// A single version source is supplied by CMake to every distribution target.
std::string applicationVersion();
enum class Distribution { development, portable, installed };
Distribution distribution(const std::filesystem::path &installation);
std::filesystem::path readerDataDirectory(const std::filesystem::path &installation);

// Shared data ownership remains independent of the installed update engine.
class InstanceLock {
  public:
    explicit InstanceLock(const std::filesystem::path &dataDirectory,bool exclusive=false,bool installed=false);
    ~InstanceLock();
    InstanceLock(const InstanceLock &)=delete;
    InstanceLock &operator=(const InstanceLock &)=delete;
  private:
    int descriptor_=-1;
    void *handle_=nullptr;
    void *mutex_=nullptr;
};
} // namespace cycode::reader
