#!/usr/bin/env python3
"""
关系检察官 Skill 质量自检脚本
基于 huashu-nuwa Phase 4 通过标准
"""

import re
import sys

def check_skill(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    results = []

    # 1. 心智模型数量 (3-7个)
    models = re.findall(r'### 模型\d+:', content)
    model_count = len(models)
    results.append(("心智模型数量", f"{model_count}个", "3-7个", "PASS" if 3 <= model_count <= 7 else "FAIL"))

    # 2. 每个模型是否有证据
    evidence_count = content.count("**证据**：")
    results.append(("模型证据", f"{evidence_count}个模型有证据", f">={model_count}个", "PASS" if evidence_count >= model_count else "FAIL"))

    # 3. 每个模型是否有局限
    limit_count = content.count("**局限**：")
    results.append(("模型局限", f"{limit_count}个模型有局限", f">={model_count}个", "PASS" if limit_count >= model_count else "FAIL"))

    # 4. 决策启发式数量 (5-10条)
    heuristics = re.findall(r'^\d+\. \*\*', content, re.MULTILINE)
    heuristics_count = len(heuristics)
    results.append(("决策启发式", f"{heuristics_count}条", "5-10条", "PASS" if 5 <= heuristics_count <= 10 else "FAIL"))

    # 5. 表达DNA
    has_dna = "## 表达DNA" in content
    dna_sections = content.count("- **") if has_dna else 0
    results.append(("表达DNA", f"{'有' if has_dna else '无'} ({dna_sections}个维度)", "有且≥4个维度", "PASS" if has_dna and dna_sections >= 4 else "FAIL"))

    # 6. 诚实边界 (至少3条具体局限)
    boundaries = content.count("- ") if "## 诚实边界" in content else 0
    results.append(("诚实边界条目", f"{boundaries}条", "≥3条", "PASS" if boundaries >= 3 else "FAIL"))

    # 7. 内在张力 (至少2对)
    tensions = re.findall(r'^\d+\. \*\*', content[content.find("核心张力"):content.find("核心张力")+500] if "核心张力" in content else "", re.MULTILINE)
    tension_count = len(tensions)
    results.append(("内在张力", f"{tension_count}对", "≥2对", "PASS" if tension_count >= 2 else "FAIL"))

    # 8. Agentic Protocol
    has_protocol = "## 回答工作流" in content or "Agentic Protocol" in content
    has_step1 = "Step 1" in content
    has_step2 = "Step 2" in content
    has_step3 = "Step 3" in content
    protocol_score = sum([has_step1, has_step2, has_step3])
    results.append(("Agentic Protocol", f"{'有' if has_protocol else '无'} (Step完成:{protocol_score}/3)", "有且3个Step", "PASS" if has_protocol and protocol_score == 3 else "FAIL"))

    # 9. 智识谱系
    has_lineage = "## 智识谱系" in content
    results.append(("智识谱系", f"{'有' if has_lineage else '无'}", "有", "PASS" if has_lineage else "FAIL"))

    # 10. 调研来源
    has_sources = "## 附录：调研来源" in content or "一手来源" in content
    results.append(("调研来源", f"{'有' if has_sources else '无'}", "有", "PASS" if has_sources else "FAIL"))

    # 11. 创建者归属
    has_attribution = "女娲" in content or "nuwa" in content
    results.append(("创建者归属", f"{'有' if has_attribution else '无'}", "有", "PASS" if has_attribution else "FAIL"))

    # 12. 版本信息
    has_version = "v3.0" in content or "version" in content.lower()
    results.append(("版本信息", f"{'有' if has_version else '无'}", "有", "PASS" if has_version else "FAIL"))

    return results

def main():
    v2_file = "relationship-prosecutor-SKILL-v2.md"
    v3_file = "relationship-prosecutor-SKILL-v3.md"

    print("=" * 60)
    print("关系检察官 Skill 质量验证报告")
    print("=" * 60)
    print()

    print("【v2 旧版本】")
    print("-" * 60)
    v2_results = check_skill(v2_file)
    v2_pass = sum(1 for _, _, _, r in v2_results if r == "PASS")
    for name, value, target, result in v2_results:
        status = "✅" if result == "PASS" else "❌"
        print(f"{status} {name}: {value} (目标: {target})")
    print(f"\n通过率: {v2_pass}/{len(v2_results)}")
    print()

    print("【v3 优化版】")
    print("-" * 60)
    v3_results = check_skill(v3_file)
    v3_pass = sum(1 for _, _, _, r in v3_results if r == "PASS")
    for name, value, target, result in v3_results:
        status = "✅" if result == "PASS" else "❌"
        print(f"{status} {name}: {value} (目标: {target})")
    print(f"\n通过率: {v3_pass}/{len(v3_results)}")
    print()

    print("=" * 60)
    print("总结")
    print("=" * 60)
    print(f"v2 旧版本通过率: {v2_pass}/{len(v2_results)} ({v2_pass*100//len(v2_results)}%)")
    print(f"v3 优化版通过率: {v3_pass}/{len(v3_results)} ({v3_pass*100//len(v3_results)}%)")

    if v3_pass == len(v3_results):
        print("\n🎉 v3 全部通过！质量验证合格。")
    else:
        print(f"\n⚠️ v3 有 {len(v3_results)-v3_pass} 项未通过，需要修复。")

if __name__ == "__main__":
    main()
