// Independent check: insert one spin at a time; keep residues modulo 1000003.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
constexpr int N=26, P=1000003;
using Row=array<int,N+1>;
int add(int x,int y) {return x+y<P?x+y:x+y-P;}
int main(){
 for(int a=1;a<=4;++a)
 for(int b=a;a+2*b<=14;++b){
   int n=a*b;
   vector<Row> f(1<<n);
   f[0][0]=1;
   for(int c=1;c+a+b<=14;++c){
     for(int p=0;p<n;++p){
       int step=1<<p;
       // The last layer bit is old. Its left and upper neighbors are new.
       int neighbors=(p%a?step/2:0)|(p>=a?step>>a:0);
       for(int start=0;start<(1<<n);start+=2*step)
       for(int v=start;v<start+step;++v){
         Row &no=f[v], &yes=f[v+step];
         int shift=3-popcount((unsigned)(v&neighbors));
         for(int i=N;i>=0;--i){
           int plus=add(no[i],yes[i]);
           int minus=add(i>=shift?no[i-shift]:0, i+1>=shift?yes[i+1-shift]:0);
           no[i]=plus;
           yes[i]=minus;
         }
       }
     }
     if(c>=b){
       Row u{};
       for(const auto &r:f) for(int i=0;i<=N;++i)u[i]=add(u[i],r[i]);
       cout<<a<<" "<<b<<" "<<c;
       for(int k:u)cout<<" "<<k;
       cout<<"\n";
     }
   }
 }
}
