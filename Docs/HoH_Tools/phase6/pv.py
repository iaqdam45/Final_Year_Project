import zlib, struct, sys
def load(src):
    raw = open(src, "rb").read(); pos = 8; idat = b""
    while pos < len(raw):
        L = struct.unpack(">I", raw[pos:pos+4])[0]; t = raw[pos+4:pos+8]
        if t == b"IHDR": W, Hh, bd, ct = struct.unpack(">IIBB", raw[pos+8:pos+18])
        if t == b"IDAT": idat += raw[pos+8:pos+8+L]
        pos += 12 + L
    d = zlib.decompress(idat); bpp = 4 if ct == 6 else 3; st = W*bpp + 1
    rows = []; prev = bytearray(W*bpp)
    for j in range(Hh):
        ft = d[j*st]; line = bytearray(d[j*st+1:(j+1)*st])
        for i in range(len(line)):
            a = line[i-bpp] if i >= bpp else 0; b = prev[i]; c = prev[i-bpp] if i >= bpp else 0
            if ft == 1: line[i] = (line[i] + a) & 255
            elif ft == 2: line[i] = (line[i] + b) & 255
            elif ft == 3: line[i] = (line[i] + (a + b)//2) & 255
            elif ft == 4:
                p = a + b - c; pa, pb, pc = abs(p-a), abs(p-b), abs(p-c)
                line[i] = (line[i] + (a if pa <= pb and pa <= pc else (b if pb <= pc else c))) & 255
        rows.append(line); prev = line
    return rows, bpp
if __name__ == '__main__':
  for f in sys.argv[1:4]:
    rows, bpp = load(f)
    print(f.split("/")[-1], [tuple(rows[int(y)+1008][(int(x)+1008)*bpp:(int(x)+1008)*bpp+bpp]) for x, y in ((-30, 200), (-60, 260), (40, 210), (-150, 300), (300, 300))])
