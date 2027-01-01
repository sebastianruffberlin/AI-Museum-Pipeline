import hashlib,unicodedata
def sha(p):
 h=hashlib.sha256()
 with open(p,"rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
 return h.hexdigest()
DASHMAP=str.maketrans({"–":"-","—":"-","‑":"-","‐":"-","’":"'","‘":"'"})
def normalize(s):
 """Casefold/NFC + collapsed whitespace + dash/apostrophe equivalence; reversible spans."""
 result=[]; positions=[];i=0
 while i<len(s):
  j=i+1
  if s[i].isspace():
   while j<len(s) and s[j].isspace():j+=1
   v=" "
  else:
   while j<len(s) and unicodedata.category(s[j]).startswith("M"):j+=1
   v=unicodedata.normalize("NFC",s[i:j]).casefold()
   v=v.translate(DASHMAP)
  result.append(v);positions.extend([(i,j)]*len(v));i=j
 return "".join(result),positions
def wordchar(c):return c.isalnum() or unicodedata.category(c).startswith("M") or c=="_"
def boundary(s,a,b):
 return (a==0 or not wordchar(s[a-1])) and (b==len(s) or not wordchar(s[b]))
def project(s,n,pos,a,b):
 if not 0<=a<b<=len(pos):return None
 if a>0 and pos[a]==pos[a-1] or b<len(pos) and pos[b-1]==pos[b]:return None
 x,y=pos[a][0],pos[b-1][1]
 return (x,y) if normalize(s[x:y])[0]==n[a:b] else None
