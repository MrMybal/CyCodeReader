#include "CyInstallerAdapter.h"
#include "WindowsCommandLine.h"
#include "cycode/Paths.h"
#include <chrono>
#include <fstream>
#include <iostream>
#ifdef _WIN32
#include <windows.h>
#include <shellapi.h>
#endif
using namespace cycode;
using namespace cycode::reader;
namespace {
void require(bool condition,const char *message) { if (!condition) throw std::runtime_error(message); }
template<class F> void refuses(F action) { bool failed=false;try {action();}catch(...){failed=true;}require(failed,"Invalid protocol accepted"); }
void write(const std::filesystem::path &path,std::string_view value) {std::filesystem::create_directories(path.parent_path());std::ofstream(path)<<value;}
}
int main() {
    try {
        auto final=installerResult(100,R"({"v":1,"type":"step","step":"check"}
{"v":1,"type":"result","code":0,"status":"up_to_date"}
{"v":1,"type":"result","code":100,"status":"update_available","latest_version":"1.2.0","app_id":"mrmybal.cycodereader"})");
        require(final.available() && final.event.at("latest_version")=="1.2.0","Did not parse final result");
        require(installerResult(102,R"({"v":1,"type":"result","code":102,"latest_version":"1.2.0"})").available(),"Ready result lost");
        require(installerResult(103,R"({"v":1,"type":"result","code":103})").code==103,"Rollback lost");
        for (const auto *bad : {"",R"({"type":"result","code":0})",R"({"v":2,"type":"result","code":0})",R"({"v":1,"type":"result","code":100})",R"({"v":1,"type":"result","code":0,"app_id":"another.app"})"}) refuses([&]{installerResult(0,bad);});
        refuses([]{installerResult(5,R"({"v":1,"type":"result","code":5,"message":"offline without cache"})");});
        const auto offline=installerResult(0,R"({"v":1,"type":"result","code":0,"offline":true,"cached":true})");
        require(offline.event.at("offline").get<bool>() && offline.event.at("cached").get<bool>(),"Cache state lost");
        const auto root=std::filesystem::temp_directory_path()/utf8Path("reader-installer-é-"+std::to_string(std::chrono::steady_clock::now().time_since_epoch().count()));
        std::filesystem::create_directories(root);
        require(installerState(root)==InstallerState::unmanaged,"Unmanaged build misidentified");
        write(root/"portable.flag","portable");require(readerDataDirectory(root)==root/"data","Portable settings moved");
        #ifdef _WIN32
        const auto cli="cyinstall.exe",ui="cyinstall-ui.exe";
#else
        const auto cli="cyinstall",ui="cyinstall-ui";
#endif
        write(root/"_cyinstall"/cli,"");
        require(installerState(root)==InstallerState::repairRequired,"Engine alone fabricated an installation");
        write(root/"_cyinstall"/ui,"");
        write(root/"_cyinstall/app-install.json",R"({"app_id":"mrmybal.cycodereader"})");
        write(root/"_cyinstall/cyinstaller.json",R"({"app":{"id":"another.app"}})");
        require(installerState(root)==InstallerState::repairRequired,"Wrong application accepted");
        write(root/"_cyinstall/cyinstaller.json",R"({"app":{"id":"mrmybal.cycodereader"}})");
        require(installerState(root)==InstallerState::managed,"Matching registration not recognized");
        {
            InstanceLock first(root/"data"),second(root/"data");
            refuses([&]{InstanceLock exclusive(root/"data",true);});
        }
#ifdef _WIN32
        const auto argument=LR"(C:\Fixture User\répertoire\)";
        const auto line=std::wstring(L"engine.exe ")+detail::quoteWindowsArgument(argument)+L" --wait-pid 42";
        int count=0;auto args=CommandLineToArgvW(line.c_str(),&count);
        require(args && count==4 && std::wstring(args[1])==argument && std::wstring(args[2])==L"--wait-pid","Windows argv lost a trailing slash");
        LocalFree(args);
#endif
        write(root/"_cyinstall/portable.json",R"({"portable_format":1,"app_id":"mrmybal.cycodereader"})");
        write(root/"_cyinstall/app-install.json",R"({"app_id":"mrmybal.cycodereader","portable":true,"install_dir":".","paths":{"config":"data/reader","data":"data/automation","cache":"data/updates","logs":"data/reports"}})");
        require(installerState(root)==InstallerState::managed,"Relative portable receipt refused");
        write(root/"_cyinstall/app-install.json",R"({"app_id":"mrmybal.cycodereader","portable":true,"install_dir":".","paths":{"config":"../escape","data":"data/automation","cache":"data/updates","logs":"data/reports"}})");
        require(installerState(root)==InstallerState::repairRequired,"Escaping portable path accepted");
        write(root/"_cyinstall/portable.json",R"({"portable_format":1,"app_id":"other.app"})");
        require(installerState(root)==InstallerState::repairRequired,"Other portable ID accepted");
        std::filesystem::remove_all(root);
        std::cout<<"CyInstaller result, registration, Unicode and process argument fixtures passed; no engine launched.\n";return 0;
    } catch(const std::exception &error) {std::cerr<<error.what()<<'\n';return 1;}
}
