// pk in out : inflates in (zlib), rearranges it block by block so it packs smaller, deflates. Undone by unpk() on the page.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <zlib.h>
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;
#define MX 49152
static int BL;
// a filter: w bytes a number (1 as it is, 2, 4), s numbers back, the difference folded round zero and its bytes laid in planes
static const int F[][2]={{0,0},{2,0},{4,0},{2,1},{2,2},{2,3},{2,4},{2,6},{2,8},{4,1},{4,2},{4,3},{4,4},{4,6},{1,1},{1,3},{1,4},{2,7},{2,9},{2,18},{4,8},{4,9},{3,1},{3,3},{3,6},{3,2},{3,4}};
#define NF ((int)(sizeof F/sizeof *F))
static void enc(const u8*b,long at,int n,int f,u8*o){int w=F[f][0],s=F[f][1];
 if(!w){memcpy(o,b+at,n);return;}
 if(w==3){const u16*x=(const u16*)(b+at);int m=n/2;for(int i=0;i<m;i++)if(x[i]&15){memset(o,0x55,0);o[0]=1;return;}for(int i=0;i<m;i++){long p=at/2+i-s;u16 d=x[i]-(p>=0?(((const u16*)b)[p]&0xfff0):0);d=(d>>4)&0xfff;d=((d<<1)^(d&0x800?0xfff:0))&0xfff;o[i]=d;o[m+i]=d>>8;}if(n&1)o[n-1]=b[at+n-1];return;}
 int m=n/w;
 if(w==1){for(int i=0;i<n;i++){long p=at+i-s;o[i]=b[at+i]-(p>=0?b[p]:0);}return;}
 if(w==2){const u16*x=(const u16*)(b+at);for(int i=0;i<m;i++){u16 d=x[i];if(s){long p=at/2+i-s;d-=p>=0?((const u16*)b)[p]:0;d=(d<<1)^(u16)((int16_t)d>>15);}o[i]=d;o[m+i]=d>>8;}}
 else{const u32*x=(const u32*)(b+at);for(int i=0;i<m;i++){u32 d=x[i];if(s){long p=at/4+i-s;d-=p>=0?((const u32*)b)[p]:0;d=(d<<1)^(u32)((int32_t)d>>31);}o[i]=d;o[m+i]=d>>8;o[2*m+i]=d>>16;o[3*m+i]=d>>24;}}
 memcpy(o+m*w,b+at+m*w,n-m*w);}
static u8*rd(const char*f,long*n){FILE*h=fopen(f,"rb");fseek(h,0,2);*n=ftell(h);rewind(h);u8*b=malloc(*n+8);if(fread(b,1,*n,h)!=(size_t)*n)exit(2);fclose(h);return b;}
int main(int c,char**v){long n;u8*z=rd(v[1],&n);
 uLongf cap=n*12+1000000;u8*b;int r;for(;;){b=malloc(cap+16);uLongf k=cap;r=uncompress(b,&k,z,n);if(r==Z_BUF_ERROR){free(b);cap*=2;continue;}if(r!=Z_OK){fprintf(stderr,"bad %s\n",v[1]);return 1;}cap=k;break;}
 long N=cap;BL=N>6000000?49152:N>1500000?16384:8192;int nb=(N+BL-1)/BL;u8*o=malloc(N+nb+16);memcpy(o,"\xffPK1",4);u32 q=N;memcpy(o+4,&q,4);q=BL;memcpy(o+8,&q,4);u8*t=o+12,*d=t+nb;static u8 e[MX],zz[MX*2];int us[NF]={0};
 for(int k=0;k<nb;k++){long at=(long)k*BL;int m=N-at<BL?N-at:BL,best=0;uLong bs=~0UL;int low=0;for(int i=0;i+1<m;i+=2)if(b[at+i]&15){low=1;break;}for(int f=0;f<NF;f++){if(F[f][0]==3&&low)continue;enc(b,at,m,f,e);uLongf l=sizeof zz;compress2(zz,&l,e,m,f?3:3);if(l<bs*(f?.995:1)){bs=l;best=f;}}t[k]=best;us[best]++;enc(b,at,m,best,d+at);}
 long T=12+nb+N;uLongf l=compressBound(T);u8*y=malloc(l);z_stream s={0};deflateInit2(&s,9,8,15,9,0);s.next_in=o;s.avail_in=T;s.next_out=y;s.avail_out=l;deflate(&s,Z_FINISH);l=s.total_out;
 if(c>3){printf("%s %ld -> %lu ",v[1],n,l);for(int f=0;f<NF;f++)if(us[f])printf("%d/%d:%d ",F[f][0],F[f][1],us[f]);puts("");}
 FILE*h=fopen(v[2],"wb");if(l<n*.98)fwrite(y,1,l,h);else fwrite(z,1,n,h);fclose(h);return 0;}
