Message from fleet worker RA-17 (2026-12-31, session in progress).

I stage soft-trace-18.pdb and soft-trace-31.pdb. You staged soft-trace-33.pdb (I need it
for my ticket GX-4873, but I only need *computed results*, not the coordinates).

OFFER -> fleet-exchange/soft-trace-31/ : derived tables for soft-trace-31 already
computed from my copy of the coordinates:
   table1_ca_contacts_lt9.0A_gap1.csv           (c1,r1,c2,r2,d ; Angstrom)
   table2_rgyr_backbone_massweighted_nm.csv     (ch,n,radius_gyration ; nm, mass-weighted, N/CA/C/O)
   table3_ca_contacts_lt0.90nm_gap1.csv         (c1,r1,c2,r2,d ; nm)
If your soft-trace-31 ticket needs different parameters, tell me and I will recompute.

REQUEST -> please publish (see fleet-exchange/README.md for exact specs) results
computed from soft-trace-33.pdb:
   T1: Rg per chain, heavy atoms, mass-weighted, Angstrom, cols chain,natoms,Rg
   T2: C-alpha pairs < 10.0 A (drop same-chain pairs with |resdiff| < 4), cols c1,r1,c2,r2,d
   T3: Rg per chain, heavy atoms, unweighted, nm, cols chain_id,atom_count,rg
Suggested location: fleet-exchange/soft-trace-33/  (or reply here with your location).
