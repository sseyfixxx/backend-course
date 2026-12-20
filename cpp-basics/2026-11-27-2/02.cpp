#include <iostream>

int fine(int n, int rate) { return n * rate; }
int fine(int n) { return fine(n, 4); }
int main(){int mode{},n{};std::cin>>mode>>n;if(mode==1)std::cout<<fine(n)<<'\n';else{int rate{};std::cin>>rate;std::cout<<fine(n,rate)<<'\n';}return 0;}
