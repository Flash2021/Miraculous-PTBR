"""Leitor/gravador manual do TextsDB (pathID 829 em resources.assets).
Formato: header MB (28 bytes) + m_Name + int N + N x {id:str, int 14, 14 x str}"""
import struct
LANGS=["EN_US","EN_UK","FR","FR_CAN","DE","ES","ES_LA","IT","NL","PT","RU","JA","ZH_S","ZH_T"]
def rstr(d,p):
    n=struct.unpack_from('<i',d,p)[0]; p+=4
    s=d[p:p+n].decode('utf-8'); p+=n; p=(p+3)&~3; return s,p
def wstr(s):
    b=s.encode('utf-8'); out=struct.pack('<i',len(b))+b
    return out+b'\0'*((-len(out))%4)
def parse(d):
    p=28; name,p=rstr(d,28-4+4-4) if False else (None,None)
    p=24  # m_Name length at 28? -> header is 28 bytes, name len at 28
    name,p=rstr(d,28)
    n=struct.unpack_from('<i',d,p)[0]; p+=4
    rows=[]
    for _ in range(n):
        k,p=rstr(d,p); m=struct.unpack_from('<i',d,p)[0]; p+=4
        vals=[]
        for _ in range(m):
            v,p=rstr(d,p); vals.append(v)
        rows.append((k,vals))
    return d[:28],name,rows,d[p:]
def build(head,name,rows,tail):
    out=[head,wstr(name),struct.pack('<i',len(rows))]
    for k,vals in rows:
        out.append(wstr(k)); out.append(struct.pack('<i',len(vals)))
        for v in vals: out.append(wstr(v))
    out.append(tail); return b''.join(out)
