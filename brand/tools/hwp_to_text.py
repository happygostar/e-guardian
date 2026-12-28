import sys, olefile, zlib, struct
def text(path):
    o=olefile.OleFileIO(path)
    hdr=o.openstream('FileHeader').read(); comp=struct.unpack('<I',hdr[36:40])[0]&1
    out=[]; n=0
    while o.exists(f'BodyText/Section{n}'):
        d=o.openstream(f'BodyText/Section{n}').read()
        if comp: d=zlib.decompress(d,-15)
        i=0
        while i+4<=len(d):
            h=struct.unpack('<I',d[i:i+4])[0]; tag=h&0x3ff; sz=h>>20; i+=4
            if sz==0xfff: sz=struct.unpack('<I',d[i:i+4])[0]; i+=4
            if tag==67:
                b=d[i:i+sz]; s=[]; j=0
                while j+1<len(b):
                    c=struct.unpack('<H',b[j:j+2])[0]
                    if c in (1,2,3,11,12,14,15,16,17,18,21,22,23): j+=16; continue
                    if c in (4,5,6,7,8,9,19,20): 
                        if c==9: s.append('\t')
                        j+=16; continue
                    if c==10 or c==13: s.append('\n'); j+=2; continue
                    if c<32: j+=2; continue
                    s.append(chr(c)); j+=2
                out.append(''.join(s).rstrip('\n'))
            i+=sz
        n+=1
    return '\n'.join(out)
for p in sys.argv[1:]:
    t=text(p); open(p+'.txt','w').write(t); print(p.split('/')[-1][:40], len(t))
