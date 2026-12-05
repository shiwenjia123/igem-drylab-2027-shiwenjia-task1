from pathlib import Path
p=Path(__file__).resolve().parent.parent / 'docking'
lines=(p/'4ey7.pdb').read_text().splitlines(True)
rec=[x for x in lines if x.startswith('ATOM  ') and x[21]=='A' and x[16] in (' ','A')]
lig=[x for x in lines if x.startswith('HETATM') and x[17:20]=='E20' and x[21]=='A' and x[16] in (' ','A')]
(p/'receptor.pdb').write_text(''.join(rec)+'END\n')
(p/'ligand_crystal.pdb').write_text(''.join(lig)+'END\n')
xyz=[[float(x[i:i+8]) for i in (30,38,46)] for x in lig if x[76:78].strip() not in ('H','D')]
print('receptor atoms',len(rec),'ligand atoms',len(lig),'center',*[round(sum(q[i] for q in xyz)/len(xyz),3) for i in range(3)])

