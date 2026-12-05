#pragma once
#include <memory>
namespace cycode::reader {
// Declare before any SDK services; stop only after their workers have joined.
class ReaderInsight {
    struct Impl;
    std::unique_ptr<Impl> impl_;
public:
    ReaderInsight();
    ~ReaderInsight();
};
}
