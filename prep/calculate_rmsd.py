from pathlib import Path
from math import sqrt
from rdkit import Chem
root=Path(__file__).resolve().parents[1]; d=root/'docking'
ref=[l for l in (d/'ligand_crystal.pdb').read_text().splitlines() if l.startswith('HETATM')]
def xyz(l): return tuple(float(l[i:i+8]) for i in (30,38,46))
def dist2(a,b): return sum((x-y)**2 for x,y in zip(a,b))
inp=[l for l in (d/'ligand.pdbqt').read_text().splitlines() if l.startswith(('ATOM  ','HETATM')) and l[77:79].strip() not in ('HD','H')]
# Use the unchanged input coordinates to connect PDBQT serials to reference atom IDs.
mapping={}
for l in inp:
 j=min(range(len(ref)),key=lambda i:dist2(xyz(l),xyz(ref[i])))
 assert dist2(xyz(l),xyz(ref[j]))<1e-5 and j not in mapping.values()
 mapping[int(l[6:11])]=j
assert len(mapping)==len(ref)==28
lines=(d/'vina_out.pdbqt').read_text().splitlines(); pose=[]
for l in lines:
 if l.startswith('ENDMDL'): break
 if l.startswith(('ATOM  ','HETATM')) and int(l[6:11]) in mapping: pose.append(l)
assert len(pose)==28
pred=[None]*28
for l in pose: pred[mapping[int(l[6:11])]]=xyz(l)
refxyz=list(map(xyz,ref)); mol=Chem.SDMolSupplier(str(d/'E20_ideal.sdf'),removeHs=True)[0]
autos=mol.GetSubstructMatches(mol,uniquify=False,maxMatches=10000)
def rms(perm): return sqrt(sum(dist2(pred[i],refxyz[perm[i]]) for i in range(28))/28)
identity=tuple(range(28)); best=min(autos,key=rms)
(d/'rmsd.txt').write_text('Top pose versus crystal E20, 28 heavy atoms, no alignment\nAtom-name RMSD = %.4f A\nSymmetry-corrected RMSD = %.4f A\nGraph automorphisms tested = %d\n'%(rms(identity),rms(best),len(autos)))
# Preserve actual reference atom order and naming for visualization.
with (d/'pose1_named.pdb').open('w') as out:
 for i,l in enumerate(ref):
  x,y,z=pred[i]; out.write(l[:30]+f'{x:8.3f}{y:8.3f}{z:8.3f}'+l[54:]+'\n')
 out.write('END\n')
print((d/'rmsd.txt').read_text())
