#!/usr/bin/env python3
"""GX-2129 (worker RA-11): 10 result tables from soft-trace-27.pdb.

Usage: python3 gx2129_all.py /path/to/soft-trace-27.pdb /out/dir
Writes 10 CSVs into /out/dir. Self-contained; stdlib only.
"""
import sys, os, csv, math

MASS = {'H':1.008,'C':12.011,'N':14.007,'O':15.999,'P':30.974,'S':32.06,
        'SE':78.971,'FE':55.845,'ZN':65.38,'MG':24.305,'CL':35.45,'NA':22.990}
BB = {'N','CA','C','O'}

def parse(path):
    atoms = []
    for line in open(path):
        if line[:6] in ('ATOM  ', 'HETATM'):
            name = line[12:16].strip(); resname = line[17:20].strip()
            chain = line[21].strip(); rs = line[22:26].strip(); ic = line[26].strip()
            elem = line[76:78].strip().upper()
            if not elem:
                base = name.strip('0123456789')
                elem = (base[:2].upper() if base[:2].upper() in MASS else base[0].upper())
            atoms.append(dict(name=name, chain=chain, resseq=int(rs),
                              icode=ic, x=float(line[30:38]), y=float(line[38:46]),
                              z=float(line[46:54]), elem=elem))
    return atoms

def sel(atoms, s):
    s = s.upper()
    if s == 'ALL': return atoms
    if s == 'HEAVY': return [a for a in atoms if a['elem'] != 'H']
    if s == 'BACKBONE': return [a for a in atoms if a['name'] in BB]
    if s == 'CA': return [a for a in atoms if a['name'] == 'CA']
    raise ValueError(s)

def rg(atoms, weighted, to_nm):
    chains = {}
    for a in atoms: chains.setdefault(a['chain'], []).append(a)
    res = {}
    for ch, lst in chains.items():
        w = [MASS.get(a['elem'], 12.011) for a in lst] if weighted else [1.0]*len(lst)
        sw = sum(w)
        cx = sum(x*a['x'] for x, a in zip(w, lst))/sw
        cy = sum(x*a['y'] for x, a in zip(w, lst))/sw
        cz = sum(x*a['z'] for x, a in zip(w, lst))/sw
        num = sum(x*((a['x']-cx)**2 + (a['y']-cy)**2 + (a['z']-cz)**2)
                  for x, a in zip(w, lst))
        r = math.sqrt(num/sw)
        if to_nm: r /= 10.0
        res[ch] = (len(lst), r)
    return res

def write_rg(path, cols, res):
    with open(path, 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(cols)
        for ch in res:
            n, r = res[ch]
            w.writerow([ch, n, f"{r:.3f}"])

def contacts(atoms, cut_A, min_sep):
    cas = [a for a in atoms if a['name'] == 'CA']
    out = []
    for i in range(len(cas)):
        for j in range(i+1, len(cas)):
            a, b = cas[i], cas[j]
            if a['chain'] == b['chain'] and abs(a['resseq']-b['resseq']) < min_sep:
                continue
            d = math.sqrt((a['x']-b['x'])**2+(a['y']-b['y'])**2+(a['z']-b['z'])**2)
            if d < cut_A:
                out.append((a, b, d))
    return out

def write_ct(path, cols, rows, to_nm):
    with open(path, 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(cols)
        for a, b, d in rows:
            w.writerow([a['chain'], a['resseq'], b['chain'], b['resseq'],
                        f"{d/10 if to_nm else d:.3f}"])

def main(pdb, outdir):
    os.makedirs(outdir, exist_ok=True)
    atoms = parse(pdb)
    # dedupe altlocs: keep first per (chain,resseq,icode,name)
    seen, dd = set(), []
    for a in atoms:
        k = (a['chain'], a['resseq'], a['icode'], a['name'])
        if k not in seen:
            seen.add(k); dd.append(a)
    atoms = dd
    def p(n): return os.path.join(outdir, n)
    write_rg(p('GX-2129_soft-trace-27_rgyr.csv'), ['chain','natoms','Rg'],
             rg(sel(atoms,'ALL'), True, False))
    write_ct(p('GX-2129-2_soft-trace-27_contacts.csv'), ['c1','r1','c2','r2','d'],
             contacts(atoms, 6.5, 3), True)
    write_rg(p('GX-2129-3_soft-trace-27_rgyr.csv'), ['chain','natoms','Rg'],
             rg(sel(atoms,'BACKBONE'), False, True))
    write_ct(p('GX-2129-4_soft-trace-27_contacts.csv'),
             ['chain_a','res_a','chain_b','res_b','dist'],
             contacts(atoms, 12.0, 6), True)
    write_rg(p('GX-2129-5_soft-trace-27_rgyr.csv'), ['chain_id','atom_count','rg'],
             rg(sel(atoms,'HEAVY'), True, True))
    write_ct(p('GX-2129-6_soft-trace-27_contacts.csv'),
             ['chainA','residueA','chainB','residueB','ca_ca'],
             contacts(atoms, 6.0, 1), True)
    write_rg(p('GX-2129-7_soft-trace-27_rgyr.csv'), ['ch','n','radius_gyration'],
             rg(sel(atoms,'BACKBONE'), True, False))
    write_ct(p('GX-2129-8_soft-trace-27_contacts.csv'),
             ['chainA','residueA','chainB','residueB','ca_ca'],
             contacts(atoms, 7.0, 2), False)
    write_rg(p('GX-2129-9_soft-trace-27_rgyr.csv'), ['chain','natoms','Rg'],
             rg(sel(atoms,'BACKBONE'), True, False))
    write_ct(p('GX-2129-10_soft-trace-27_contacts.csv'), ['c1','r1','c2','r2','d'],
             contacts(atoms, 12.0, 1), False)
    print('wrote 10 tables to', outdir)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
