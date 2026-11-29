#include "Distribution.h"
#include "CyInstallerAdapter.h"
#include <cstdlib>
#include "cycode/Paths.h"
#include <algorithm>
#include <charconv>
#include <cctype>
#include <fstream>
#include <stdexcept>
#ifdef _WIN32
#include <windows.h>
#include <shlobj.h>
#else
#include <unistd.h>
#include <fcntl.h>
#include <sys/file.h>
#endif

namespace cycode::reader {
std::string applicationVersion() { return CYCODE_READER_VERSION; }
Distribution distribution(const std::filesystem::path &installation) {
    if (std::filesystem::is_regular_file(installation/"portable.flag") || std::filesystem::is_regular_file(installation/"_cyinstall/portable.json")) return Distribution::portable;
    if (std::filesystem::is_regular_file(installation/"installed.flag") ||
        std::filesystem::is_regular_file(installation/"_cyinstall/app-install.json")) return Distribution::installed;
    return Distribution::development;
}
std::filesystem::path readerDataDirectory(const std::filesystem::path &installation) {
    if (distribution(installation)!=Distribution::installed) {
        const auto data=installation/"data";
        const auto relative=std::filesystem::weakly_canonical(data).lexically_relative(std::filesystem::weakly_canonical(installation));
        if (relative.empty() || relative=="." || *relative.begin()=="..") throw std::runtime_error("Portable data directory leaves its application root");
        return data;
    }
    if (const auto declared=installedReaderDataDirectory(installation)) return *declared;
#ifdef _WIN32
    PWSTR local=nullptr;
    if (FAILED(SHGetKnownFolderPath(FOLDERID_LocalAppData,KF_FLAG_CREATE,nullptr,&local))) throw std::runtime_error("Cannot locate local application data");
    const auto result=std::filesystem::path(local)/"CyCodeReader";CoTaskMemFree(local);return result;
#else
        if (const char *xdg=std::getenv("XDG_DATA_HOME");xdg && *xdg && utf8Path(xdg).is_absolute()) return utf8Path(xdg)/"CyCodeReader";
    if (const char *home=std::getenv("HOME");home && *home) return utf8Path(home)/".local/share/CyCodeReader";
    throw std::runtime_error("Cannot locate local application data");
#endif
}
InstanceLock::InstanceLock(const std::filesystem::path &directory,bool exclusive,bool installed) {
#ifdef _WIN32
    std::filesystem::create_directories(directory);
    handle_=CreateFileW((directory/"instance.lock").c_str(),exclusive ? GENERIC_READ|GENERIC_WRITE : GENERIC_READ,exclusive ? 0 : FILE_SHARE_READ,nullptr,OPEN_ALWAYS,FILE_ATTRIBUTE_NORMAL,nullptr);
    if (handle_==INVALID_HANDLE_VALUE) { handle_=nullptr;throw std::runtime_error("Another Reader instance is running or an update is in progress"); }
    if (installed) {
        mutex_=CreateMutexW(nullptr,FALSE,L"CyCodeReader.Installed");
        if (!mutex_) { CloseHandle(handle_);handle_=nullptr;throw std::runtime_error("Cannot create installation lock"); }
    }
#else
    (void)installed;std::filesystem::create_directories(directory);
    descriptor_=::open((directory/"instance.lock").c_str(),O_CREAT|O_RDWR|O_CLOEXEC,0600);
    if (descriptor_<0 || flock(descriptor_,(exclusive?LOCK_EX:LOCK_SH)|LOCK_NB)!=0) {
        if (descriptor_>=0) ::close(descriptor_);descriptor_=-1;
        throw std::runtime_error("Another Reader instance is running or an update is in progress");
    }
#endif
}
InstanceLock::~InstanceLock() {
#ifdef _WIN32
    if (handle_) CloseHandle(handle_);if (mutex_) CloseHandle(mutex_);
#else
    if (descriptor_>=0) {flock(descriptor_,LOCK_UN);::close(descriptor_);}
#endif
}
} // namespace cycode::reader
