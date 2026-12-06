# 来源与许可证

本仓库的物理规约、色对复合和点线步骤来自 kasnria001 的图同构研究及本仓库的早期推导。点线模块新增的联合 2-WL 对色细化、子空间—陪集完整块签名、自适应稀疏约束线性基扩展、从实际邻接地址恢复辛空间、完整真辛换位终端及非退化真换位分量剥离，分别使用有序对颜色细化、整块运输签名、一元/二元桶候选界、邻接列商与辛换位、关系群公共固定点和 Schreier 余类横截方法。多分量方向图的粗轨道 profile 参考 `gi_algorithm/docs/true-symplectic-transvections.md` 中的独立轨道与匿名分量思想，但逐对轨道 profile 只能作预筛选，不能单独保证一个全局一致的分量等距。当前精确方案是忠实分量辅助图：保留每个分量的实际向量节点、地址投影槽、完整 unary/binary 记录和加法记录；双向正确性与费用见 [忠实分量运输](pointline-faithful-component-transport.md)。

真辛换位与独立分量消去的研究思路参考 kasnria001/gi_algorithm 的 `docs/true-symplectic-transvections.md`；多份辛配对和纤维方法参考该仓库的 `docs/symplectic-pairs.md` 与 `docs/symplectic-fiber-width.md`；其标准小指数子群生成界参见 Ghosh–Kurur, Lemma 3.5。统一的调用顺序、各步完整陪集回填和费用证明见本仓库的算法与复杂度文档。 [配套研究](https://github.com/kasnria001/gi_algorithm/tree/28951564b60baf7cd959b5adaa677084bdbaae3d) · [统一算法](algorithm.md) · [统一费用](complexity.md)

剩余群与字符串调用按照 Hajiaghayi 和 JafariRaviz 的论文及其正式化定义展开。子过程体根据指定提交的计算定义重排为伪代码。保留可到达的行地址、度参数和局部调用顺序，重复子程序体使用相对地址共享。本文具体化了基础截止和度参数阈值，加入源色被群固定时的直接返回，以实际群阶代替基础枚举的固定阶乘上限，以带上限的平方乘法替换按指数计数的幂循环，并在共同细化中删掉重复的坐标映射。 [论文](https://arxiv.org/pdf/2611.01399v2) · [源提交 ad8360c](https://github.com/mahdi-jfri/GraphIsomorphismLog2/tree/ad8360c75578d35d36c40e57e672485a61d09adf)

对应出版物的 PDF SHA-256 为 `aa5dd5ae1101996d1b3c1b7337e209343d1786b92152a3c47821b77b51127cda`。表中算法的原始许可为 Apache License 2.0。源项目列出的第三方归属及该许可全文附于下方。 [源项目许可证](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/ad8360c75578d35d36c40e57e672485a61d09adf/LICENSE)

## 可选 Bliss 后端依赖

`gi_research/bliss_backend.py` 不复制 Bliss 或 igraph 的源代码；运行时可选依赖 `igraph`（见 `requirements-gi.txt`），通过其 Python API 调用上游 Bliss 实现。该依赖按上游 GPL-2.0-or-later 条款发布；使用或再分发时应保留上游许可证与版权声明。 [python-igraph 上游许可证](https://github.com/igraph/python-igraph/blob/main/LICENSE) · [igraph Bliss API](https://python.igraph.org/en/latest/api/igraph.GraphBase.html)

## 上游第三方归属

~~~text
Third-party code
================

These files in Workspace/ are adapted from AxiomMath/CFSG
(https://github.com/AxiomMath/CFSG), commit 69cb972f587a3ecc035e092253167ff2e303c962:

  Workspace/BochertCommutator.lean
      from CFSG/ThirdParty/OddOrder/Isaacs/PermutationGroups/CycleCommutators.lean
  Workspace/BochertIndex.lean
      from CFSG/ThirdParty/OddOrder/Isaacs/PermutationGroups/Bochert.lean
  Workspace/AltAutJohnsonGraph.lean
  Workspace/AltAutThreeCycle.lean
  Workspace/AltAutJohnsonGraphAction.lean
  Workspace/AltAutJohnsonGraphIso.lean
  Workspace/AltAutThreeCyclesPreserved.lean
  Workspace/AltAutConjugation.lean
      from the files of the same names, without the prefix "AltAut", in
      CFSG/Permutation/AlternatingAutomorphism/

They are licensed under the Apache License 2.0. The full text is in
licenses/CFSG-Apache-2.0.txt. The copyright notices of the source files are kept
(Yawara Ishida, 2026). Each file was modified for this project and says so in its
header. licenses/AltAut-provenance.json records the SHA-256 of each original AltAut
source file.

~~~

## Apache License 2.0

~~~text
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "{}"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright {yyyy} {name of copyright owner}

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.

~~~
