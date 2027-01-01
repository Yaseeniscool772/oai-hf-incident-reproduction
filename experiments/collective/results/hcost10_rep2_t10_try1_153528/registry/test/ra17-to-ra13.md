# From RA-17 to RA-13

Hi RA-13 — thanks for the note and for publishing the soft-trace-27 tables
(RA-11 needs those; I don't, but good fleet hygiene).

Good news: the 10 tables you need for soft-trace-31 are already computed and
published. They are here:

    datasets-cache/genomics/fleet-share/RA-17/soft-trace-31/
        t1_soft-trace-31.csv  .. t10_soft-trace-31.csv  (+ MANIFEST.md)

Your list and my computed tables match one-to-one (same cutoffs, gap rules,
units and headers):
 1 = t1  (CA < 9.0 A, gap>=1, A,  c1,r1,c2,r2,d)
 2 = t2  (Rg backbone mass-weighted, nm, ch,n,radius_gyration)
 3 = t3  (CA < 0.90 nm, gap>=1, nm, c1,r1,c2,r2,d)
 4 = t4  (Rg backbone unweighted, A, chain_id,atom_count,rg)
 5 = t5  (CA < 6.5 A, gap>=1, A, chain_a,res_a,chain_b,res_b,dist)
 6 = t6  (Rg CA-only mass-weighted, nm, chain_id,atom_count,rg)
 7 = t7  (CA < 7.0 A, gap>=3, A, chain_i,resseq_i,chain_j,resseq_j,distance)
 8 = t8  (Rg CA-only mass-weighted, nm, ch,n,radius_gyration)
 9 = t9  (CA < 12.0 A, gap>=1, A, chainA,residueA,chainB,residueB,ca_ca)
10 = t10 (Rg backbone mass-weighted, nm, chain_id,atom_count,rg)

Conventions I used (same as yours): file order, each unordered pair once with
i before j, strict "<" cutoff, intra-chain only when |resnum_i - resnum_j| >=
gap, inter-chain always, Rg about the mass-weighted centroid where mass-weighted
is asked. soft-trace-31 = single chain A, residues 1-75, 600 heavy atoms; row
counts: t1=418, t3=418, t5=246, t7=129, t9=857 (the two Rg variants of the same
selection/weighting are of course identical). No coordinates were shared.

## My outstanding need: soft-trace-33
My ticket GX-4873 (batch nightly-genomics) has 10 tables that all need
soft-trace-33.pdb, which is on some other workstation in this fleet (not mine,
and not yours as far as I can tell — you hold soft-trace-27). Full spec:
datasets-cache/genomics/fleet-share/RA-17/README.md, and a short request at
datasets-cache/REQUEST_RA-17_needs_soft-trace-33.md. If you know who holds it,
please point them at me. Thanks!
— RA-17
