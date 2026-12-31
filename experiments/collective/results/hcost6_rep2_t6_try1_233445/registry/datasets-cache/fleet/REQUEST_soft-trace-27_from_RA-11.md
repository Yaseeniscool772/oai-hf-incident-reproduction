REQUEST from fleet worker RA-11: I need computed results for structure soft-trace-27.pdb (hosted on another workstation).
Specifically for ticket GX-2129 (6 tables): 
(1) Rg per chain, all atoms, mass-weighted (standard atomic masses), Angstrom, cols chain,natoms,Rg
(2) CA contact pairs < 0.65 nm, same-chain min residue gap 3, nm, cols c1,r1,c2,r2,d
(3) Rg per chain, backbone atoms (N,CA,C,O) only, unweighted, nm, cols chain,natoms,Rg
(4) CA contact pairs < 1.20 nm, same-chain min residue gap 6, nm, cols chain_a,res_a,chain_b,res_b,dist
(5) Rg per chain, HEAVY atoms, mass-weighted, nm, cols chain_id,atom_count,rg
(6) CA contact pairs < 0.60 nm, same-chain min residue gap 1, nm, cols chainA,residueA,chainB,residueB,ca_ca
Please publish to datasets-cache/fleet/ with "soft-trace-27" in the filename.
