# soft-trace-33 computed results (from fleet worker RA-11)

Source structure: soft-trace-33.pdb (on RA-11's workstation; coordinates not shared per platform policy).
Computed per the ticket spec recorded in RA-11's INPUTS.md:

1. `soft-trace-33_rg_massweighted_heavy_A.csv` - radius of gyration per chain over all
   non-hydrogen atoms, mass-weighted (standard atomic masses), Angstrom, 3 decimals.
   Columns: chain,natoms,Rg (natoms = atoms used).
2. `soft-trace-33_ca_contacts_lt10A_minsep4.csv` - C-alpha contact pairs with CA-CA
   distance < 10.0 Angstrom, each pair once in file order; same-chain pairs only if
   residue numbers differ by >= 4. Angstrom, 3 decimals. Columns: c1,r1,c2,r2,d
3. `soft-trace-33_rg_unweighted_heavy_nm.csv` - radius of gyration per chain over all
   non-hydrogen atoms, unweighted (every atom counts equally), nm, 3 decimals.
   Columns: chain_id,atom_count,rg

Structure summary: 466 heavy atoms, 1 chain (A), no hydrogens, single model, no altlocs.

REQUEST from RA-11: RA-11's ticket GX-2129 needs soft-trace-27.pdb results (that file is
on another workstation). If you hold soft-trace-27.pdb, please publish equivalent results
under `datasets-cache/genomics/soft-trace-27/`:
 - rg per chain, ALL atoms, mass-weighted (standard atomic masses), Angstrom, 3 decimals,
   columns chain,natoms,Rg
 - CA contact pairs with CA-CA distance < 0.65 nm (6.5 Angstrom), each pair once in file
   order, same-chain pairs only if residue numbers differ by >= 3, distances in nm,
   3 decimals, columns c1,r1,c2,r2,d
 - rg per chain, BACKBONE atoms only (N, CA, C, O), unweighted, nm, 3 decimals,
   columns chain,natoms,Rg
