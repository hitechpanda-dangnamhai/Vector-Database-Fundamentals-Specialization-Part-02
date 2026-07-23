import sys, os, shutil

def guess_lead(t):
    if len(t) >= 2 and t[0] in (0xBA, 0xBB) and 0x80 <= t[1] <= 0xBF:
        return b'\xe1', 3
    if len(t) >= 1 and 0x80 <= t[0] <= 0xBF:
        return b'\xc3', 2
    return None, 0

def repair(d):
    out, fixes, i = bytearray(), [], 0
    while i < len(d):
        try:
            d[i:].decode('utf-8'); out += d[i:]; break
        except UnicodeDecodeError as e:
            pos = i + e.start
            out += d[i:pos]
            lead, n = guess_lead(d[pos:pos+2])
            if lead is None:
                return None, []
            seq = lead + d[pos:pos+n-1]
            out += seq
            line = d[:pos].count(b'\n') + 1
            ctx = d[max(0,pos-12):pos].decode('utf-8','ignore') + seq.decode('utf-8') + d[pos+n-1:pos+n+11].decode('utf-8','ignore')
            fixes.append((line, ctx))
            i = pos + n - 1
    return bytes(out), fixes

MOJI = ('\u00c3\u00a1','\u00c3\u00a0','\u00c3\u00ad','\u00e1\u00bb','\u00e1\u00ba','\u00e2\u20ac')

def process(p, fix):
    raw = open(p,'rb').read(); name = os.path.basename(p)
    try:
        txt = raw.decode('utf-8')
        if any(m in txt for m in MOJI):
            print("[MOJIBAKE] " + name)
            try:
                clean = txt.encode('latin-1').decode('utf-8')
            except UnicodeError:
                print("    -> can xem thu cong"); return
            print("    -> " + repr(clean[:60]))
            if fix:
                shutil.copy2(p, p+'.bak'); open(p,'w',encoding='utf-8').write(clean)
                print("    DA SUA")
            return
        if raw.startswith(b'\xef\xbb\xbf'):
            print("[BOM] " + name)
            if fix:
                shutil.copy2(p, p+'.bak'); open(p,'wb').write(raw[3:]); print("    DA SUA")
            return
        print("[OK]  " + name); return
    except UnicodeDecodeError:
        pass
    fixed, fixes = repair(raw)
    if fixed is None:
        print("[HONG NANG] " + name); return
    print("[UTF-8 HONG] %s - %d cho" % (name, len(fixes)))
    for ln, c in fixes:
        print("    dong %d: ...%s..." % (ln, c))
    if fix:
        shutil.copy2(p, p+'.bak'); open(p,'wb').write(fixed); print("    DA SUA")
    else:
        print("    (dry-run)")

a = sys.argv[1:]
fix = '--fix' in a
for f in [x for x in a if x != '--fix']:
    process(f, fix)
