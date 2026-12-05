# 4EY7 再对接：乙酰胆碱酯酶与多奈哌齐

> 面向高中生和大一同学的可复现示例。先看图，再跟着“像拼乐高一样拆分与重组”的步骤走一遍。所有数值均来自本目录实际运行；README 不代表实验室实验证明药效。

## 先看结果

选择 **4EY7**：人乙酰胆碱酯酶（AChE）与多奈哌齐复合物。晶体中多奈哌齐的配体代码为 **E20**，位于蛋白质 A 链。Vina 1.2.7 对接排名第一的分数为 **−12.19 kcal/mol**。将预测位姿与晶体位姿按同一蛋白坐标系直接比较、使用配体 28 个重原子计算，原子名称对应 RMSD 为 **0.3411 Å**；枚举分子图对称对应后的 RMSD 也是 **0.3411 Å**。按题目采用的 2 Å 标准，本次再对接成功。

可以把 RMSD 想成两套对应原子坐标的平均错位程度：越接近 0 越重合。这里没有先把两个配体各自“搬到一起”再计算，因而保留了位置和方向偏差。Vina 的 −12.19 是程序的打分函数输出，不是实测结合自由能，也不能单凭它证明临床疗效。

## 三张图与图注

- [图 1：整体结合位置](figures/figure1_overview.png) — 灰蓝色卡通表示乙酰胆碱酯酶，橙色棒状表示晶体多奈哌齐；配体位于蛋白质内部的结合沟槽中。
- [图 2：晶体姿势与预测姿势叠合](figures/figure2_superposition.png) — 橙色为实验晶体姿势，青绿色为 Vina 排名第一姿势；两者重原子 RMSD 为 **0.3411 Å**，可见本次计算较好地重现了已知姿势。
- [图 3：口袋相互作用特写](figures/figure3_pocket.png) — 展示多奈哌齐及周围关键残基，青色虚线标示 E20 O24 与 PHE295 主链 N 的约 2.94 Å 近距离接触；这是基于距离的“可能氢键”提示，不应当作单凭几何就已证实的化学结论。

图片均由 PyMOL ray tracing 渲染，尺寸 2400 × 1800 px，白底，自定义配色。对应 `.pml` 文件位于 `pymol/`。

## 给初学者的流程：像拼乐高一样做再对接

1. **拿到“装配好的样品”**：从 RCSB PDB 下载 4EY7 原始结构。它像一个已经把药物放进蛋白质的乐高模型，坐标记录了晶体实验观察到的位置。原始文件保存在 `docking/4ey7.pdb`。
2. **拆成受体与配体**：保留 A 链蛋白原子作为受体，取出 A 链 E20 作为晶体配体。题目规定的水、NAG、EDO 和 NO3 不进入受体。`receptor.pdb`、`ligand_crystal.pdb` 保存拆分结果。蛋白质像“锁”，多奈哌齐像待放回去的“钥匙”。
3. **补上计算所需信息**：原子坐标只告诉我们原子在哪里，还需补氢、部分电荷、键和可旋转键等信息。E20 的键连接从 RCSB `E20_ideal.sdf` 模板读取，晶体坐标按 PDB 原子名/模板顺序转移；之后 Open Babel 为配体和受体加氢、生成 PDBQT 并计算 Gasteiger 部分电荷。多奈哌齐在生理附近 pH 下的碱性胺以质子化状态处理，电荷总和约 +1。准备文件是 `ligand.pdbqt` 和 `receptor.pdbqt`。
4. **给 Vina 画搜索框**：以原始配体重原子的几何中心作为盒中心（−14.108, −43.833, 27.670 Å），三边各 24 Å。可以想成在蛋白口袋周围划定一个搜索区域，让程序集中尝试把钥匙放回锁孔附近，而不是在整个空间乱找。
5. **搜索并打分**：Vina 生成多个候选姿势，按打分排序。参数在 `docking/config.txt`，完整输出在 `docking/vina.log` 和 `docking/vina_out.pdbqt`。第一名打分 −12.19 kcal/mol。
6. **与晶体答案核对**：把第一名的 28 个重原子和晶体中相同原子逐一对应，计算 RMSD。脚本 `prep/calculate_rmsd.py` 会将预测坐标与晶体坐标直接比较，不进行额外刚体对齐，也会枚举对称等价原子；结果保存在 `docking/rmsd.txt`，可视化用坐标为 `docking/pose1_named.pdb`。
7. **解释边界**：低 RMSD 表明这套准备与搜索参数在“已知配体、已知晶体结构”这个具体案例中重现得好。它不等同于盲测，也不保证其他配体、蛋白构象或参数同样准确。晶体结构里的水、离子、蛋白质质子化状态、配体构象、打分近似都会影响结果。

## README 要求回答的问题

### 1. 再对接究竟验证什么？
再对接先从蛋白质—配体晶体结构中拿走已知配体，再让对接程序在原口袋里重新寻找姿势。把预测位置与晶体实验观察到的位置比较，能检查结构预处理、搜索范围和采样是否足以重现这个已知复合物。它验证的是这套流程在这个体系上的重现能力，不是药物疗效，也不能证明对所有新分子都可靠。本次排名第一的位姿 RMSD 为 0.3411 Å，低于 2 Å 标准。

### 2. RMSD 是多少，是否成功？
**0.3411 Å；成功**（低于 2 Å）。第一名 Vina score 为 −12.19 kcal/mol。注意 Vina 输出表中的 `rmsd l.b./u.b.` 是候选姿势相对于第一名的差异，不是本实验要求的预测姿势—晶体姿势 RMSD；后者由脚本单独计算。

### 3. 哪一步最费时，如何解决？
最费时的是 Windows 环境安装和输入文件质量核对：开始时 Vina 在 Conda 源中不可用，下载也不稳定；此外，第一次生成的 PDBQT 没有保留多奈哌齐质子化后应有的净电荷。最终用官方 Vina Windows 发布程序运行，并用 RCSB E20 化学模板保留键连接、转移晶体坐标，再经 MOL2 显式计算 Gasteiger 部分电荷。检查发现配体 PDBQT 电荷总和约 +1.002 后重新运行；用 PyMOL 逐张检查出图，并通过脚本独立核对 RMSD。

## 软件、版本与复现

本次实际使用 Windows 11、AutoDock Vina 1.2.7、Open Babel 3.2.1、PyMOL Open-Source 3.1.0、RDKit 2026.09.3。PDBQT 文件已随项目保存，通常复现无需重做预处理。若要从 PDB 原子坐标重新生成配体：

```powershell
python prep/extract_initial.py
# 从 RCSB 下载 E20_ideal.sdf 到 docking/ 后：
python prep/build_ligand.py
obabel docking/ligand_crystal_bonded.sdf -O docking/ligand_prepared.mol2 -p 7.4 --partialcharge gasteiger
obabel docking/ligand_prepared.mol2 -O docking/ligand.pdbqt
obabel docking/receptor.pdb -O docking/receptor_prepared.mol2 -p 7.4 --partialcharge gasteiger
obabel docking/receptor_prepared.mol2 -O docking/receptor.pdbqt -xr
```

然后在 `docking/` 目录运行：

```powershell
vina --config config.txt --out vina_out.pdbqt
python ../prep/calculate_rmsd.py
```

不同 Open Babel 版本对 PDB 蛋白质的键级与受体加氢可能略有差异；因此建议同时检查受体芳香环、活性位点和 PDBQT 的原子类型/电荷。Open Babel 对本结构发出芳香键 kekulize 警告，虽然受体文件生成、Vina 运行和 pose RMSD 均成功，但这是本示例的已知局限。更严格的研究应采用经过验证的受体准备流程（例如 Meeko/其他 AutoDock 工具），明确活性位点质子化，并做多次随机种子或交叉参数检查。不要把本次自动准备视为唯一正确的化学模型。

## 文件索引

- `docking/`：原始结构、拆分结构、SDF 模板与坐标、准备后的受体/配体 PDBQT、config、Vina 日志和 pose、RMSD。
- `pymol/`：三张图的 PyMOL 命令脚本。
- `prep/`：初始结构提取、配体坐标转移和 RMSD 计算脚本。
- `AI_USAGE.md`：AI 辅助范围与人工核对说明。

PDB 来源：RCSB PDB，结构 ID 4EY7；E20 理想化化学结构来自 RCSB Chemical Component Dictionary。AutoDock Vina 仅用于计算预测，不替代实验测定。
