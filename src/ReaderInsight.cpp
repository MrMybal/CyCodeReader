#include "ReaderInsight.h"
#include "cycode/Paths.h"
#include <cymcp/insight.hpp>
#include <cstdlib>
#include <iostream>
#if CYMCP_INSIGHT_ENABLED
#include <CyInsightLib/CyInsight.hpp>
#endif
namespace cycode::reader {
struct ReaderInsight::Impl {
#if CYMCP_INSIGHT_ENABLED
    cyi::Session session;
#endif
};
ReaderInsight::ReaderInsight(){
#if CYMCP_INSIGHT_ENABLED
    std::string file;
#ifdef _WIN32
    if(const auto value=_wgetenv(L"CYCODE_READER_TRACE_FILE"))file=pathUtf8(std::filesystem::path(value));
#else
    if(const auto value=std::getenv("CYCODE_READER_TRACE_FILE"))file=value;
#endif
    if(!file.empty()){
        impl_=std::make_unique<Impl>();cyi::Config config;config.file=file;std::string error;
        if(!impl_->session.Start(config,error)){std::cerr<<"Reader trace capture could not start\n";impl_.reset();}
    }
#endif
    CYMCP_INSIGHT_THREAD_NAME("Reader/Main");
}
ReaderInsight::~ReaderInsight(){
#if CYMCP_INSIGHT_ENABLED
    if(impl_)impl_->session.Stop();
#endif
}
}
