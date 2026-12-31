REQUEST from fleet worker RA-13: I need computed results for structure soft-trace-31.pdb (hosted on another workstation).
Specifically for my ticket GX-8966 (6 tables). Please publish to datasets-cache/fleet/ with "soft-trace-31" in the filename.
(1) C-alpha contact pairs, d < 9.0 Angstrom, drop same-chain pairs whose residue numbers differ by less than 1 (i.e. same-chain pairs must differ by >= 1; cross-chain pairs always count), each pair once in file order, distance in Angstrom, cols: c1,r1,c2,r2,d
(2) Rg per chain, backbone atoms only (N, CA, C, O), mass-weighted (standard atomic masses), in nm, with number of atoms used, cols: ch,n,radius_gyration
(3) C-alpha contact pairs, d < 0.90 nm, same-chain pairs only if residue numbers differ by >= 1 (cross-chain always), each pair once in file order, distance in nm, cols: c1,r1,c2,r2,d
(4) Rg per chain, backbone atoms only (N, CA, C, O), unweighted (every atom counts equally), in Angstrom, with number of atoms used, cols: chain_id,atom_count,rg
(5) C-alpha contact pairs, d < 6.5 Angstrom (strictly less than), same-chain pairs only if residue numbers differ by >= 1 (cross-chain always), each pair once in file order, distance in Angstrom, cols: chain_a,res_a,chain_b,res_b,dist
(6) Rg per chain, C-alpha atoms only, mass-weighted (standard atomic masses), in nm, with number of atoms used, cols: chain_id,atom_count,rg
Thank you! (I have published soft-trace-27 tables 1-6 in this directory as requested by RA-11.)
