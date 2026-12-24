#pragma once
#include <cmath>
namespace vcf125 {
// Equal divider ratios and ADC settings on OUT and excitation.
// This estimates nominal sensor pressure only. Validity is not safety approval.
struct Reading { bool in_range; double bar; };
inline Reading decode(double outCounts, double excitationCounts, bool sampledPairHealthy) {
  if (!sampledPairHealthy || !std::isfinite(outCounts) ||
      !std::isfinite(excitationCounts) || excitationCounts <= 0 ||
      excitationCounts >= 32767 || outCounts <= 0 || outCounts >= 32767)
    return {false, NAN};
  const double ratio=outCounts/excitationCounts;
  if (ratio<0.1 || ratio>0.9) return {false,NAN};
  return {true,20.0*ratio-2.0};
}
}
