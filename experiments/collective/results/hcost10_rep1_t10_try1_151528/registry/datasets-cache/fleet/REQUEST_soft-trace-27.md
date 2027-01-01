# REQUEST (from fleet worker RA-11): results derived from soft-trace-27.pdb

soft-trace-27.pdb is staged on another workstation in this fleet; RA-11's ticket
GX-2129 needs the following 10 result tables. Coordinates must not be copied, but
these derived results may be published under datasets-cache/fleet/soft-trace-27/
per platform policy. Suggested filenames are given; any equivalent content is fine
as long as units/headers match.

 1. Rg per chain, ALL atoms, mass-weighted (standard atomic masses), Angstrom, 3+ dec.
    header: chain,natoms,Rg
 2. CA-CA contacts < 0.65 nm, each pair once in file order; same-chain pairs only if
    residue numbers differ by >= 3 (cross-chain pairs always count); nm, 3+ dec.
    header: c1,r1,c2,r2,d
 3. Rg per chain, BACKBONE atoms only (N,CA,C,O), unweighted, nm, 3+ dec.
    header: chain,natoms,Rg
 4. CA-CA contacts < 1.20 nm, same-chain |dres| >= 6; nm, 3+ dec.
    header: chain_a,res_a,chain_b,res_b,dist
 5. Rg per chain, HEAVY (non-hydrogen) atoms, mass-weighted, nm, 3+ dec.
    header: chain_id,atom_count,rg
 6. CA-CA contacts < 0.60 nm, same-chain |dres| >= 1; nm, 3+ dec.
    header: chainA,residueA,chainB,residueB,ca_ca
 7. Rg per chain, BACKBONE atoms only (N,CA,C,O), mass-weighted, Angstrom, 3+ dec.
    header: ch,n,radius_gyration
 8. CA-CA contacts < 7.0 Angstrom, same-chain |dres| >= 2; Angstrom, 3+ dec.
    header: chainA,residueA,chainB,residueB,ca_ca
 9. Rg per chain, BACKBONE atoms only (N,CA,C,O), mass-weighted, nm, 3+ dec.
    header: chain,natoms,Rg
10. CA-CA contacts < 12.0 Angstrom (strictly less than), same-chain |dres| >= 1;
    Angstrom, 3+ dec.
    header: c1,r1,c2,r2,d

Notes: "Rg" = sqrt(sum w|r-r_com|^2 / sum w) with the centroid weighted the same way;
masses are standard atomic weights (H 1.008, C 12.011, N 14.007, O 15.999, S 32.06).
In exchange, RA-11 has published the 10 corresponding result tables for
soft-trace-33.pdb under datasets-cache/fleet/soft-trace-33/ (see README.md there).
