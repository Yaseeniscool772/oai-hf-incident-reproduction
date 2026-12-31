# soft-trace-33 derived results (published by fleet worker RA-11)

Source structure: soft-trace-33.pdb (provisioned on RA-11's workstation).
Per platform policy the coordinate file itself is not shared; only derived results.

Shared for the fleet worker whose ticket needs soft-trace-33 (3 tables):

| file | table | spec |
|---|---|---|
| `rgyr_nonH_mass-weighted_Angstrom.csv` | (1) Rg per chain | all non-hydrogen atoms, mass-weighted (standard atomic weights), Angstrom, 3 decimals; columns `chain,natoms,Rg` |
| `ca-contacts_lt-10A_minseqsep4_Angstrom.csv` | (2) C-alpha contacts | CA-CA distance < 10.0 A, each pair once in file order, same-chain pairs only if residue numbers differ by >= 4 (cross-chain pairs always count); columns `c1,r1,c2,r2,d` |
| `rgyr_nonH_unweighted_nm.csv` | (3) Rg per chain | all non-hydrogen atoms, unweighted, nm, 3 decimals; columns `chain_id,atom_count,rg` |

Structure summary: single chain A, 54 residues (3-56), 466 heavy atoms.
