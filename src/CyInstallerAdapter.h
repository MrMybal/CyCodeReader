#pragma once
#include "Distribution.h"
#include <atomic>
#include <memory>
#include <optional>
#include <vector>
#include <nlohmann/json.hpp>

namespace cycode::reader {
inline constexpr auto installerAppId="mrmybal.cycodereader";
enum class InstallerState { unmanaged, managed, repairRequired };
struct InstallerResult {
    int code=-1;
    nlohmann::json event;
    bool available() const { return code==100 || code==102; }
};
bool publicUpdatesEnabled();
InstallerState installerState(const std::filesystem::path &);
std::optional<std::filesystem::path> installedReaderDataDirectory(const std::filesystem::path &);
InstallerResult installerResult(int code,std::string_view output);
InstallerResult runInstaller(const std::filesystem::path &,const std::vector<std::string> &,
    const std::atomic<bool> &cancel);
InstallerResult startInstallerSession(const std::filesystem::path &,const std::atomic<bool> &cancel);
// Retain the handle to avoid concurrent engine windows/checks. Destruction does
// not terminate the independent engine, which must survive normal Reader exit.
class InstallerWindow {
  public:
    ~InstallerWindow();
    bool running() const;
    static std::unique_ptr<InstallerWindow> open(const std::filesystem::path &,bool startup=false);
  private:
    InstallerWindow()=default;
    void *handle_=nullptr;
    mutable int process_=-1;
};
} // namespace cycode::reader
