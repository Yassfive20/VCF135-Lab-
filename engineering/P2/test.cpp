#include "pressure.hpp"
#include <cassert>
int main(){
 using vcf125::decode;
 for(int p=0;p<=16;p++){
   for(int rail=18000;rail<=22000;rail+=100){
     auto r=decode((p+2)*rail/20,rail,true);
     assert(r.in_range && std::abs(r.bar-p)<1e-8);
   }
 }
 assert(!decode(0,20000,true).in_range);
 assert(!decode(11000,0,true).in_range);
 assert(!decode(20000,20000,true).in_range);
 assert(!decode(11000,20000,false).in_range);
 assert(!decode(11000,32767,true).in_range);
 assert(!decode(NAN,20000,true).in_range);
}
