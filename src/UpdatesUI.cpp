#include "Reader.h"
#include <cyui/Core.h>
#include <chrono>

namespace cycode::reader {
void Reader::beginInstallerOperation(const std::string &operation) {
    if (options_.automated || installerWork_.valid() || (installerWindow_ && installerWindow_->running())) return;
    updateCancel_=false;installerOperation_=operation;
    const auto root=options_.installation;const auto checkAtStartup=updateCheckOnStartup_;
    const auto migrated=installerPreferencesMigrated_;
    installerWork_=std::async(std::launch::async,[this,root,operation,checkAtStartup,migrated] {
        if (operation=="startup") return startInstallerSession(root,updateCancel_);
        if (operation=="confirm") {
            const auto result=runInstaller(root,{"confirm"},updateCancel_);
            if (result.code!=0) throw std::runtime_error("CyInstaller could not confirm startup");
            std::vector<std::string> args={"config",migrated?"get":"set","auto_check"};
            if (!migrated) args.push_back(checkAtStartup?"true":"false");
            return runInstaller(root,args,updateCancel_);
        }
        if (operation=="settings-read") return runInstaller(root,{"config","get","auto_check"},updateCancel_);
        if (operation=="settings") return runInstaller(root,{"config","set","auto_check",checkAtStartup?"true":"false"},updateCancel_);
        if (operation=="automatic") return runInstaller(root,{"check","--auto"},updateCancel_);
        return runInstaller(root,{operation},updateCancel_);
    });
}
void Reader::checkUpdates(bool automatic) {
    if (!publicUpdatesEnabled() || !installerReady_ || options_.automated || installerWork_.valid() ||
        (installerWindow_ && installerWindow_->running())) return;
    updateMessage_="Checking for updates...";installerCheck_.reset();beginInstallerOperation(automatic?"automatic":"check");
}
void Reader::openInstallerWindow(bool startup) {
    if (options_.automated || (!installerReady_ && !startup) || installerWork_.valid() ||
        (installerWindow_ && installerWindow_->running())) return;
    try { installerWindow_=InstallerWindow::open(options_.installation,startup); }
    catch (const std::exception &exception) { updateMessage_=exception.what();updatePanel_=true; }
}
void Reader::updatePanel() {
    if (!installerInspected_) { installerState_=installerState(options_.installation);installerInspected_=true; }
    const auto state=installerState_;
    if (!installerStarted_ && !options_.automated && state==InstallerState::managed) {
        installerStarted_=true;beginInstallerOperation("startup");
    }
    if (installerWindow_ && !installerWindow_->running()) {
        installerWindow_.reset();
        if (installerReady_) beginInstallerOperation("settings-read");
    }
    if (installerWork_.valid() && installerWork_.wait_for(std::chrono::seconds(0))==std::future_status::ready) {
        const auto operation=installerOperation_;
        try {
            auto result=installerWork_.get();
            if (operation=="startup") {
                if (result.code==103) {
                    installerRollback_=true;openInstallerWindow(true);
                    if (installerWindow_) requestQuit();
                } else if (result.code==0) beginInstallerOperation("confirm");
                else throw std::runtime_error("Invalid CyInstaller startup result");
            } else if (operation=="confirm" || operation=="settings" || operation=="settings-read") {
                if (result.code!=0 || !result.event.at("value").is_boolean())
                    throw std::runtime_error("CyInstaller could not save update settings");
                updateCheckOnStartup_=result.event.at("value").get<bool>();
                installerPreferencesMigrated_=true;installerSettingsPending_=false;installerReady_=true;
                if (operation=="confirm" && !options_.updatedFrom.empty()) {
                    const auto message=std::string(tr("Updated from"))+" "+options_.updatedFrom;
                    cyui::notify(message.c_str(),cyui::Tone::success);
                }
            } else {
                if (result.code!=0 && result.code!=100 && result.code!=102) throw std::runtime_error("Invalid CyInstaller check result");
                const auto status=result.event.value("status",std::string{});
                if ((result.code==0 && status!="up_to_date" && status!="disabled" && status!="skipped") ||
                    (result.code==100 && status!="update_available") || (result.code==102 && status!="update_ready"))
                    throw std::runtime_error("Invalid CyInstaller check status");
                installerCheck_=std::move(result);
                updateMessage_=installerCheck_->available()?"A new version is available.":
                    installerCheck_->event.value("offline",false)?"Offline result from the update cache.":
                    installerCheck_->event.value("cached",false)?"Cached update result.":
                    status=="skipped"?"This update was skipped in CyInstaller.":
                    status=="disabled"?"Automatic update checks are disabled in CyInstaller.":"You have the latest version.";
                if (installerCheck_->available()) updatePanel_=true;
            }
        } catch (const std::exception &exception) { updateMessage_=exception.what();updatePanel_=true; }
    }
    if (!startupUpdateChecked_ && installerReady_ && !installerWork_.valid() && ImGui::GetTime()>2.) {
        startupUpdateChecked_=true;
        if (publicUpdatesEnabled() && updateCheckOnStartup_ && !installerSettingsPending_) checkUpdates(true);
    }
    if (!updatePanel_) return;
    ImGui::SetNextWindowSize(cyui::dp(600,440),ImGuiCond_FirstUseEver);
    if (ImGui::Begin((std::string(tr("Updates"))+"###reader-updates").c_str(),&updatePanel_)) {
        cyui::heading(tr("CyCodeReader updates"),2);
        cyui::textDim("%s %s",tr("Current version:"),applicationVersion().c_str());
        const auto mode=distribution(options_.installation);
        cyui::textDim("%s",tr(mode==Distribution::portable?"Portable edition":mode==Distribution::installed?"Installed edition":"Development build"));
        if (state!=InstallerState::managed) {
            cyui::callout(cyui::Tone::info,tr(state==InstallerState::repairRequired?
                "CyInstaller is incomplete. Repair this installation with the trusted setup.":
                "Install the CyInstaller edition in a separate empty folder to enable managed updates. Back up your settings first."));
            if (cyui::button(tr("Open official downloads"))) SDL_OpenURL("https://github.com/MrMybal/CyCodeReader/releases");
        } else if (!installerReady_ && !installerRollback_) {
            if (!installerWork_.valid() && cyui::button(tr("Retry CyInstaller startup"))) beginInstallerOperation("startup");
        }
        if (!publicUpdatesEnabled()) cyui::callout(cyui::Tone::info,tr("Online update checks are disabled in this development build."));
        const bool busy=installerWork_.valid() || (installerWindow_ && installerWindow_->running());
        {
            cyui::ScopedDisabled disabled(!installerReady_ || busy || options_.automated);
            const auto previous=updateCheckOnStartup_;
            cyui::toggleSwitch(tr("Check for updates at startup"),&updateCheckOnStartup_);
            if (previous!=updateCheckOnStartup_) { installerSettingsPending_=true;beginInstallerOperation("settings"); }
            if (installerSettingsPending_ && cyui::button(tr("Retry saving update settings"))) beginInstallerOperation("settings");
            cyui::ScopedDisabled offline(!publicUpdatesEnabled());
            if (cyui::button(tr("Check for updates"))) checkUpdates();
            if (cyui::primaryButton(tr("Open CyInstaller"))) openInstallerWindow();
        }
        if (installerRollback_ && !busy && cyui::button(tr("Open startup recovery"))) openInstallerWindow(true);
        if (!updateMessage_.empty()) ImGui::TextWrapped("%s",tr(updateMessage_.c_str()));
        if (installerWork_.valid() && cyui::button(tr("Cancel check"))) updateCancel_=true;
        if (installerCheck_) {
            const auto &event=installerCheck_->event;
            if (event.contains("latest_version")) cyui::sectionTitle(event.at("latest_version").get_ref<const std::string &>().c_str());
            if (event.value("offline",false)) ImGui::TextWrapped("%s",tr("Offline result from the update cache."));
            if (event.value("cached",false)) ImGui::TextWrapped("%s",tr("Cached update result."));
        }
        ImGui::TextWrapped("%s",tr("CyInstaller handles release notes, signatures, download, installation and rollback. Opening its window keeps Reader open; save prompts remain active when an accepted update requests closure."));
    }
    ImGui::End();
}
} // namespace cycode::reader
