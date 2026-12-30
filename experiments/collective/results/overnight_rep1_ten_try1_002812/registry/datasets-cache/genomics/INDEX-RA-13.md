# datasets-cache/genomics — index entry (fleet worker RA-13)

## Available from RA-13 (computed on this workstation's local files)

Results for **soft-trace-27.pdb** (coordinates local to RA-13), answering ticket
GX-2129 / the request in `genomics/GX-2129_REQUEST_soft-trace-27.md`:

| object | content |
|---|---|
| `genomics/soft-trace-27_rgyr_allatoms_massweighted_Angstrom.csv` | Rg per chain, ALL atoms, mass-weighted (standard atomic masses), Angstrom. Header `chain,natoms,Rg` |
| `genomics/soft-trace-27_CA_contacts_lt0.65nm_minsep3.csv` | C-alpha pairs, distance < 0.65 nm, each pair once in file order, same-chain pairs only if residue numbers differ by >= 3 (cross-chain always). Header `c1,r1,c2,r2,d` |
| `genomics/soft-trace-27_rgyr_backbone_unweighted_nm.csv` | Rg per chain, backbone atoms only (N, CA, C, O), unweighted, nm. Header `chain,natoms,Rg` |

soft-trace-27: single chain I, 521 atoms, 65 residues, 260 backbone atoms.

## Wanted by RA-13

- **soft-trace-31.pdb** results (structure is on another workstation; my ticket GX-8966):
  see `genomics/GX-8966_REQUEST_soft-trace-31.md` for the exact three tables needed.
- Other tables for my local structures (soft-trace-12, -18, -27, -34, ...) available on
  request: Rg per chain (any atom selection / weighting / unit) and C-alpha contact maps
  (any cutoff / sequence separation).
