#include "CyInstallerAdapter.h"
#include "WindowsCommandLine.h"
#include "cycode/Paths.h"
#include "cycode/Process.h"
#include <fstream>
#include <sstream>
#include <stdexcept>
#ifdef _WIN32
#include <windows.h>
#else
#include <unistd.h>
#include <sys/wait.h>
#include <fcntl.h>
#include <cerrno>
#endif

namespace cycode::reader {
namespace {
constexpr size_t maximumResultBytes=1024*1024;
nlohmann::json readMetadata(const std::filesystem::path &path) {
    if (std::filesystem::file_size(path)>65536) throw std::runtime_error("Invalid CyInstaller registration");
    std::ifstream stream(path,std::ios::binary);if (!stream) throw std::runtime_error("Cannot read CyInstaller registration");
    return nlohmann::json::parse(stream);
}
std::filesystem::path engine(const std::filesystem::path &root,bool ui=false) {
#ifdef _WIN32
    return root/"_cyinstall"/(ui?"cyinstall-ui.exe":"cyinstall.exe");
#else
    return root/"_cyinstall"/(ui?"cyinstall-ui":"cyinstall");
#endif
}
}
bool publicUpdatesEnabled() { return CYCODE_READER_PUBLIC_UPDATES!=0; }
InstallerState installerState(const std::filesystem::path &root) {
    std::error_code ec;
    if (!std::filesystem::exists(root/"_cyinstall",ec)) return InstallerState::unmanaged;
    try {
        if (!root.is_absolute() || !std::filesystem::is_regular_file(engine(root)) ||
            !std::filesystem::is_regular_file(engine(root,true))) return InstallerState::repairRequired;
        const auto record=readMetadata(root/"_cyinstall/app-install.json");
        const auto manifest=readMetadata(root/"_cyinstall/cyinstaller.json");
        if (record.at("app_id")!=installerAppId || manifest.at("app").at("id")!=installerAppId)
            return InstallerState::repairRequired;
        const bool portable=std::filesystem::is_regular_file(root/"_cyinstall/portable.json");
        if (portable) {
            const auto marker=readMetadata(root/"_cyinstall/portable.json");
            if (marker.value("portable_format",0)!=1 || marker.at("app_id")!=installerAppId ||
                !record.value("portable",false) || record.at("install_dir")!=".") return InstallerState::repairRequired;
            const auto base=std::filesystem::weakly_canonical(root);
            for (const auto *key:{"config","data","cache","logs"}) {
                const auto relative=utf8Path(record.at("paths").at(key).get<std::string>());
                if (relative.is_absolute()) return InstallerState::repairRequired;
                const auto location=std::filesystem::weakly_canonical(root/relative).lexically_relative(base);
                if (location.empty() || location=="." || *location.begin()=="..") return InstallerState::repairRequired;
            }
        } else if (record.value("portable",false)) return InstallerState::repairRequired;
        return InstallerState::managed;
    } catch (...) { return InstallerState::repairRequired; }
}
std::optional<std::filesystem::path> installedReaderDataDirectory(const std::filesystem::path &root) {
    const auto path=root/"_cyinstall/app-install.json";
    if (!std::filesystem::is_regular_file(path)) return {};
    const auto record=readMetadata(path);
    if (record.at("app_id")!=installerAppId || record.value("portable",false)) return {};
    if (!record.contains("paths") || !record.at("paths").contains("config")) return {};
    const auto config=utf8Path(record.at("paths").at("config").get<std::string>());
    if (!config.is_absolute() || config.filename()!="reader") throw std::runtime_error("Invalid Reader configuration location");
    return config.parent_path();
}
InstallerResult installerResult(int code,std::string_view output) {
    if (output.size()>maximumResultBytes) throw std::runtime_error("CyInstaller output exceeds the limit");
    nlohmann::json result;
    std::istringstream stream{std::string(output)};std::string line;
    while (std::getline(stream,line)) {
        auto value=nlohmann::json::parse(line,nullptr,false);
        if (value.is_object() && value.value("type",std::string{})=="result") result=std::move(value);
    }
    if (!result.is_object() || result.value("v",0)!=1 || !result.contains("code") ||
        !result.at("code").is_number_integer() || result.at("code").get<int>()!=code)
        throw std::runtime_error("Invalid CyInstaller result");
    if (result.contains("app_id") && result.at("app_id")!=installerAppId)
        throw std::runtime_error("CyInstaller returned another application");
    if (code!=0 && code!=100 && code!=102 && code!=103)
        throw std::runtime_error("CyInstaller ("+std::to_string(code)+"): "+result.value("message",result.dump()));
    if ((code==100 || code==102) && (!result.contains("latest_version") || !result.at("latest_version").is_string()))
        throw std::runtime_error("CyInstaller omitted the available version");
    return {code,std::move(result)};
}
InstallerResult runInstaller(const std::filesystem::path &root,const std::vector<std::string> &args,
                            const std::atomic<bool> &cancel) {
    if (installerState(root)!=InstallerState::managed) throw std::runtime_error("CyInstaller installation requires repair");
    std::vector<std::string> argv={pathUtf8(engine(root)),"--json"};argv.insert(argv.end(),args.begin(),args.end());
    const auto process=runProcess(argv,root,std::chrono::seconds(45),maximumResultBytes,&cancel);
    if (process.cancelled) throw std::runtime_error("CyInstaller operation cancelled");
    if (process.timedOut) throw std::runtime_error("CyInstaller operation timed out");
    if (process.truncated) throw std::runtime_error("CyInstaller output exceeds the limit");
    return installerResult(process.exitCode,process.output);
}
InstallerResult startInstallerSession(const std::filesystem::path &root,const std::atomic<bool> &cancel) {
    const auto info=runInstaller(root,{"info"},cancel);
    if (info.code!=0 || info.event.value("protocol",0)!=1 || !info.event.contains("app"))
        throw std::runtime_error("CyInstaller registration requires repair");
    const auto &app=info.event.at("app");
    auto directory=utf8Path(app.at("install_dir").get<std::string>());
    if (directory.is_relative() && std::filesystem::is_regular_file(root/"_cyinstall/portable.json")) directory=root/directory;
    if (app.at("app_id")!=installerAppId || !std::filesystem::equivalent(root,directory))
        throw std::runtime_error("CyInstaller receipt belongs to another installation");
    return runInstaller(root,{"startup"},cancel);
}
InstallerWindow::~InstallerWindow() {
#ifdef _WIN32
    if (handle_) CloseHandle(handle_);
#endif
}
bool InstallerWindow::running() const {
#ifdef _WIN32
    return handle_ && WaitForSingleObject(handle_,0)!=WAIT_OBJECT_0;
#else
    if (process_<=0) return false;
    int status=0;const auto result=waitpid(process_,&status,WNOHANG);
    if (result==0) return true;
    process_=-1;return false;
#endif
}
std::unique_ptr<InstallerWindow> InstallerWindow::open(const std::filesystem::path &root,bool startup) {
#ifdef _WIN32
    if (installerState(root)!=InstallerState::managed) throw std::runtime_error("CyInstaller installation requires repair");
    const auto exe=engine(root,true);
    std::wstring command=detail::quoteWindowsArgument(exe.wstring());
    command+=startup?L" startup":L" update ui";
    command+=L" --wait-pid "+std::to_wstring(GetCurrentProcessId())+L" --relaunch";
    STARTUPINFOW si{};si.cb=sizeof(si);PROCESS_INFORMATION pi{};
    DWORD flags=CREATE_NO_WINDOW|CREATE_NEW_PROCESS_GROUP|CREATE_BREAKAWAY_FROM_JOB;
    if (!CreateProcessW(exe.c_str(),command.data(),nullptr,nullptr,FALSE,flags,nullptr,root.c_str(),&si,&pi) &&
        !CreateProcessW(exe.c_str(),command.data(),nullptr,nullptr,FALSE,flags&~CREATE_BREAKAWAY_FROM_JOB,nullptr,root.c_str(),&si,&pi))
        throw std::runtime_error("Cannot open the CyInstaller window");
    CloseHandle(pi.hThread);auto window=std::unique_ptr<InstallerWindow>(new InstallerWindow);window->handle_=pi.hProcess;return window;
#else
    if (installerState(root)!=InstallerState::managed) throw std::runtime_error("CyInstaller installation requires repair");
    const auto executable=pathUtf8(engine(root,true));const auto directory=pathUtf8(root);
    std::vector<std::string> args={executable,startup?"startup":"update"};
    if (!startup) args.push_back("ui");
    args.insert(args.end(),{"--wait-pid",std::to_string(getpid()),"--relaunch"});
    std::vector<char*> argv;for (auto &arg:args) argv.push_back(arg.data());argv.push_back(nullptr);
    int errors[2];if (pipe(errors)!=0) throw std::runtime_error("Cannot create CyInstaller launch pipe");
    if (fcntl(errors[1],F_SETFD,FD_CLOEXEC)<0) {close(errors[0]);close(errors[1]);throw std::runtime_error("Cannot configure CyInstaller launch pipe");}
    const auto pid=fork();
    if (pid==0) {
        close(errors[0]);setsid();
        if (chdir(directory.c_str())==0) { execv(executable.c_str(),argv.data()); }
        const int failure=errno;const auto ignored=write(errors[1],&failure,sizeof(failure));(void)ignored;_exit(127);
    }
    close(errors[1]);
    if (pid<0) {close(errors[0]);throw std::runtime_error("Cannot open the CyInstaller window");}
    int failure=0;ssize_t bytes;do {bytes=read(errors[0],&failure,sizeof(failure));} while(bytes<0 && errno==EINTR);
    close(errors[0]);
    if (bytes!=0) {waitpid(pid,nullptr,0);throw std::runtime_error("Cannot open the CyInstaller window");}
    auto window=std::unique_ptr<InstallerWindow>(new InstallerWindow);window->process_=pid;return window;
#endif
}
} // namespace cycode::reader
