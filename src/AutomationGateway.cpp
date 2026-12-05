#include "Automation.h"
#include "cycode/Paths.h"
#include <cymcp/insight.hpp>
#if CYCODE_READER_HAS_CODE_MODE
#include <cymcp/code_mode.hpp>
#endif
#ifdef _WIN32
#ifndef NOMINMAX
#define NOMINMAX
#endif
#include <windows.h>
#elif defined(__APPLE__)
#include <mach-o/dyld.h>
#endif
#include <fstream>
#include <algorithm>
namespace cycode::reader {
std::string sdkOperationName(std::string name){
    if(name.starts_with("op_"))name.erase(0,3);
    if(!name.starts_with("cy_")&&name.find('.')==std::string::npos){const auto split=name.find('_');if(split!=std::string::npos)name[split]='.';}
    return name;
}
std::string nativeOperationName(std::string name){
    if(name.starts_with("op_"))name.erase(0,3);
    if(!name.starts_with("cy_")&&!name.starts_with("remote.")){const auto split=name.find('.');if(split!=std::string::npos)name[split]='_';}
    return name;
}
void Automation::addDiscovery(const std::string &name){
    const auto spec=registry_->describe(name);cymcp::Operation op;
    op.name=sdkOperationName(name);op.description=spec.at("description");op.input_schema=spec.at("inputSchema");op.output_schema=spec.value("outputSchema",Json{{"type","object"}});
    op.read_only=contracts_.at(name).value("readOnly",false);
    op.handler=[this,name](const Json &p,const cymcp::CallContext &c){return registry_->invoke(name,p,c);};discovery_->add(std::move(op));
}
std::filesystem::path readerDocumentationDirectory(const std::filesystem::path &executable){
    auto actual=std::filesystem::absolute(executable);
#ifdef _WIN32
    std::wstring buffer(32768,L'\0');const auto count=GetModuleFileNameW(nullptr,buffer.data(),DWORD(buffer.size()));
    if(count&&count<buffer.size()){buffer.resize(count);actual=buffer;}
#elif defined(__linux__)
    std::error_code error;const auto image=std::filesystem::read_symlink("/proc/self/exe",error);if(!error)actual=image;
#elif defined(__APPLE__)
    uint32_t size=4096;std::string buffer(size,'\0');
    if(_NSGetExecutablePath(buffer.data(),&size)!=0){buffer.resize(size);if(_NSGetExecutablePath(buffer.data(),&size)!=0)buffer.clear();}
    if(!buffer.empty())actual=utf8Path(buffer.c_str());
#endif
    auto base=actual.parent_path();
    for(int depth=0;depth<8&&!base.empty();++depth){
        if(std::filesystem::is_regular_file(base/"Documentation/DocAI.md"))return base/"Documentation";
        if(base==base.parent_path())break;base=base.parent_path();
    }
    return {};
}
namespace {
std::string fileUri(const std::filesystem::path &file){
    auto bytes=pathUtf8(std::filesystem::absolute(file));std::replace(bytes.begin(),bytes.end(),'\\','/');
    const char* hex="0123456789ABCDEF";std::string uri=bytes.starts_with('/')?"file://":"file:///";
    for(unsigned char c:bytes){if((c>='a'&&c<='z')||(c>='A'&&c<='Z')||(c>='0'&&c<='9')||std::string_view("/:-._~").find(c)!=std::string_view::npos)uri+=char(c);else{uri+='%';uri+=hex[c>>4];uri+=hex[c&15];}}
    return uri;
}
}
void Automation::registerDocumentation(){
    if(!options_.documentation)return;
    const auto directory=options_.documentationDirectory;
    if(!directory.empty())for(const auto &entry:std::vector<std::pair<std::string,std::filesystem::path>>{
        {"reader://documentation/ai",directory/"DocAI.md"},
        {"reader://documentation/manual",directory/"DocData/manifest.json"}}){
        const auto &[uri,file]=entry;
        if(!std::filesystem::is_regular_file(file)||std::filesystem::is_symlink(file))continue;
        const auto size=std::filesystem::file_size(file);const auto stamp=std::filesystem::last_write_time(file);
        if(size>32*1024*1024)throw cymcp::Error("InvalidOptions","Bundled documentation exceeds the resource budget");
        cymcp::Resource resource;resource.uri=uri;resource.name=uri.ends_with("/ai")?"CyCodeReader AI guide":"Complete bilingual CyDoc manual data";
        resource.description="Bundled documentation, read only on explicit request; no external file or network fetch.";
        resource.mime_type=uri.ends_with("/ai")?"text/markdown":"application/json";resource.size=size;
        resource.read=[file,size,stamp](size_t offset,size_t length,const cymcp::CallContext &c){
            c.cancellation.check();
            if(std::filesystem::is_symlink(file)||std::filesystem::file_size(file)!=size||std::filesystem::last_write_time(file)!=stamp)throw cymcp::Error("ResourceChanged","Bundled documentation changed; reconnect to refresh it");
            if(offset>=size)return std::string{};
            std::ifstream input(file,std::ios::binary);if(!input)throw cymcp::Error("ResourceUnavailable","Cannot open bundled documentation");
            input.seekg(std::streamoff(offset));std::string result(std::min(length,size-offset),'\0');input.read(result.data(),std::streamsize(result.size()));
            if(size_t(input.gcount())!=result.size())throw cymcp::Error("ResourceChanged","Bundled documentation read was incomplete");
            c.cancellation.check();return result;
        };
        resources_->add(std::move(resource));
    }
    if(!options_.documentationLinks.empty())return;
    const auto add=[this](std::string id,std::string title,std::string uri,std::string kind,std::string format,std::string mime,std::string language){
        cymcp::DocumentationLink d;d.id=std::move(id);d.title=std::move(title);d.uri=std::move(uri);d.kind=std::move(kind);d.format=std::move(format);d.mime_type=std::move(mime);d.language=std::move(language);d.version=CYCODE_READER_VERSION;options_.documentationLinks.push_back(std::move(d));
    };
    if(resources_->readable("reader://documentation/ai"))add("ai-guide","CyCodeReader AI integration guide","reader://documentation/ai","ai","markdown","text/markdown","en");
    if(resources_->readable("reader://documentation/manual"))add("manual-data","Complete CyCodeReader manual, both languages and page anchors","reader://documentation/manual","app","json","application/json","");
    if(!directory.empty()&&std::filesystem::is_regular_file(directory/"Documentation.html")){
        const auto uri=fileUri(directory/"Documentation.html");
        add("manual-en","CyCodeReader complete manual (English)",uri+"#/en/overview","app","cydoc","text/html","en");
        add("manual-fr","Manuel complet CyCodeReader (français)",uri+"#/fr/overview","app","cydoc","text/html","fr");
    }
}
cymcp::ToolGatewayOptions Automation::gatewayOptions() const{
    cymcp::ToolGatewayOptions options;options.inline_bytes=options_.inlineBytes;
    if(options_.documentation)options.documentation=options_.documentationLinks;
    return options;
}
std::shared_ptr<const cymcp::Registry> Automation::tools(const std::string &principal,bool compact) const{
    if(!compact&&!options_.codeMode&&!options_.documentation)return principal.empty()?registry_:view(principal);
    auto result=principal.empty()?discovery_:view(principal,true);
    std::shared_ptr<const cymcp::Registry> gateway;
#if CYCODE_READER_HAS_CODE_MODE
    if(options_.codeMode){cymcp::CodeModeOptions options;options.workers=options_.codeModeWorkers;options.gateway=gatewayOptions();gateway=std::make_shared<cymcp::CodeModeGateway>(result,options,resources_)->tools();}
    else
#endif
    gateway=std::make_shared<cymcp::ToolGateway>(result,gatewayOptions(),resources_)->tools();
    auto bound=std::make_shared<cymcp::Registry>(cymcp::Policy::allow_all());
    for(const auto &spec:gateway->describe()){
        cymcp::Operation op;op.name=spec.at("name");op.description=spec.at("description");op.input_schema=spec.at("inputSchema");op.output_schema=spec.value("outputSchema",Json{{"type","object"}});
        op.read_only=spec.value("annotations",Json::object()).value("readOnlyHint",false);
        const auto name=op.name;op.handler=[gateway,principal,name](const Json &p,const cymcp::CallContext &incoming){
            auto c=incoming;if(!principal.empty())c.principal=principal;auto args=p;
            if((name=="cy_tools_describe"||name=="cy_tools_call")&&args.contains("name")&&args.at("name").is_string())args["name"]=sdkOperationName(args.at("name"));
            return gateway->invoke(name,args,c);
        };bound->add(std::move(op));
    }
    bound->set_change_feed(changes_);return bound;
}
}
