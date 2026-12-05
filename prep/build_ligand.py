from pathlib import Path
from rdkit import Chem
from rdkit.Geometry import Point3D
root=Path(__file__).resolve().parents[1]
d=root/'docking'
m=Chem.SDMolSupplier(str(d/'E20_ideal.sdf'), removeHs=True)[0]
assert m and m.GetNumAtoms()==28
pdb=[x for x in (d/'ligand_crystal.pdb').read_text().splitlines() if x.startswith('HETATM')]
assert len(pdb)==28
conf=m.GetConformer()
for i,line in enumerate(pdb):
    assert m.GetAtomWithIdx(i).GetSymbol().upper()==line[76:78].strip().upper()
    assert line[12:16].strip()[1:]==str(i+1)
    conf.SetAtomPosition(i,Point3D(*[float(line[j:j+8]) for j in (30,38,46)]))
m=Chem.AddHs(m, addCoords=True)
w=Chem.SDWriter(str(d/'ligand_crystal_bonded.sdf')); w.write(m); w.close()
print('28 atoms transferred by RCSB E20 atom order; hydrogens added')
