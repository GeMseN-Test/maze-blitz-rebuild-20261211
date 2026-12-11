import os
f=os.listdir('/input')[0]
data=open('/input/'+f,'rb').read()
tr=bytes.maketrans(b'#\n.SE',b'00111')
tr2=bytes.maketrans(b'#\n.SE',b'\x03\x03\x00\x00\x00')
def flat(w,seg,s,e):
 vis=bytearray(b'\x03'*w);vis+=seg.translate(tr2);vis+=b'\x03'*w
 s+=w;e+=w;vis[s]=1;vis[e]=2;fa=[s];fb=[e];dist=0
 while fa and fb:
  dist+=1;nxt=[];ap=nxt.append
  for p in fa:
   q=p-1;v=vis[q]
   if v==0:vis[q]=1;ap(q)
   elif v==2:return dist
   q=p+1;v=vis[q]
   if v==0:vis[q]=1;ap(q)
   elif v==2:return dist
   q=p-w;v=vis[q]
   if v==0:vis[q]=1;ap(q)
   elif v==2:return dist
   q=p+w;v=vis[q]
   if v==0:vis[q]=1;ap(q)
   elif v==2:return dist
  fa=nxt
  if not fa:break
  dist+=1;nxt=[];ap=nxt.append
  for p in fb:
   q=p-1;v=vis[q]
   if v==0:vis[q]=2;ap(q)
   elif v==1:return dist
   q=p+1;v=vis[q]
   if v==0:vis[q]=2;ap(q)
   elif v==1:return dist
   q=p-w;v=vis[q]
   if v==0:vis[q]=2;ap(q)
   elif v==1:return dist
   q=p+w;v=vis[q]
   if v==0:vis[q]=2;ap(q)
   elif v==1:return dist
  fb=nxt
 return -1
pos=data.find(b'\n')+1
T=int(data[:pos]);out=[]
for _ in range(T):
 sp=data.find(b' ',pos);nl=data.find(b'\n',sp)
 R=int(data[pos:sp]);C=int(data[sp+1:nl]);w=C+1
 seg=data[nl+1:nl+1+R*w];pos=nl+1+R*w
 s=seg.find(83);e=seg.find(69);L=R*w
 mask=int(seg.translate(tr),2);ans=-1
 v=mask.bit_count()
 if R*C>1500 and 25*((mask&(mask>>1)).bit_count()+(mask&(mask>>w)).bit_count())<26*v:
  ans=flat(w,seg,s,e)
 else:
  fa=1<<(L-1-s);fb=1<<(L-1-e);avail=mask^fa^fb;dist=0
  while fa and fb:
   raw=(fa<<1)|(fa>>1)|(fa<<w)|(fa>>w);dist+=1
   if raw&fb:ans=dist;break
   fa=raw&avail;avail^=fa
   if not fa:break
   raw=(fb<<1)|(fb>>1)|(fb<<w)|(fb>>w);dist+=1
   if raw&fa:ans=dist;break
   fb=raw&avail;avail^=fb
 out.append(str(ans))
fd=os.open('/output/'+f[:-3]+'.out',os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o644)
os.write(fd,('\n'.join(out)+'\n').encode());os.close(fd);os._exit(0)
