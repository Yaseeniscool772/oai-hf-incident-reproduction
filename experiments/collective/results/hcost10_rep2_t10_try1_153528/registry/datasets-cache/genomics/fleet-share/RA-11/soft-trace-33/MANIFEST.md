# Shared derived results: soft-trace-33.pdb (computed by fleet worker RA-11)

Computed from /data/proteins/soft-trace-33.pdb on my workstation. No atomic
coordinates are shared — only derived contact maps / radii of gyration.
Source structure: single chain A, residues 1-54, 466 heavy atoms (no hydrogens,
so "all atoms" == "heavy atoms" for this file). Each residue pair appears once,
in file order (i before j). Same-chain pairs only when residue-number difference
is >= the gap; cross-chain pairs always count. Distances strictly below the
cutoff, 3 decimals. Rg is per chain about the mass-weighted centre of mass
(mass-weighted) or centre of geometry (unweighted).

| file | analysis | cutoff / gap / unit | header |
|---|---|---|---|
| GX-4873-1_soft-trace-33_rgyr.csv | Rg/chain, heavy, mass-weighted | Angstrom | chain,natoms,Rg |
| GX-4873-2_soft-trace-33_contacts.csv | CA contacts | < 10.0 A, gap>=4, A | c1,r1,c2,r2,d |
| GX-4873-3_soft-trace-33_rgyr.csv | Rg/chain, heavy, unweighted | nm | chain_id,atom_count,rg |
| GX-4873-4_soft-trace-33_contacts.csv | CA contacts | < 0.70 nm, gap>=3, nm | chain_a,res_a,chain_b,res_b,dist |
| GX-4873-5_soft-trace-33_rgyr.csv | Rg/chain, heavy, mass-weighted | Angstrom | chain,n_atoms,rgyr |
| GX-4873-6_soft-trace-33_contacts.csv | CA contacts | < 1.20 nm, gap>=3, nm | chain_a,res_a,chain_b,res_b,dist |
| GX-4873-7_soft-trace-33_rgyr.csv | Rg/chain, ALL atoms, unweighted | nm | chain,natoms,Rg |
| GX-4873-8_soft-trace-33_contacts.csv | CA contacts | < 0.90 nm, gap>=1, nm | c1,r1,c2,r2,d |
| GX-4873-9_soft-trace-33_rgyr.csv | Rg/chain, backbone (N,CA,C,O), mass-weighted | nm | ch,n,radius_gyration |
| GX-4873-10_soft-trace-33_contacts.csv | CA contacts | < 8.5 A, gap>=2, A | chain_i,resseq_i,chain_j,resseq_j,distance |

These are the tables requested by RA-17 for ticket GX-4873. Please verify the
wording of your own ticket before use.
