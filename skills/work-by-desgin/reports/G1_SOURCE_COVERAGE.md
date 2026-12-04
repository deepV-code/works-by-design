# G1 来源覆盖

原文件保持原字节；SHA-256 `11f89b2888ad3ccb8669bcf81977aff7c956b23feebffcc593fc11952eef41f2`。原件 `[LOCAL_PROJECTS]/desgin skill/Modern-iOS-Design-Skill-Autonomous-Kit/source/modern-ios-design-rules-original.txt`。

注意：wc -l 为 1671 个换行符；文件末尾无换行，实际 1672 个 LF 行。文本另含 12 个 U+2028；不能用 str.splitlines() 作为来源行号。

```json
{
  "source_records": 797,
  "canonical_entries": 742,
  "source_rule_records": 557,
  "source_antipattern_records": 195,
  "unnumbered_records": 184,
  "duplicate_original_ids": {
    "D1-23": 2,
    "D1-24": 2,
    "D1-25": 2,
    "D1-26": 2,
    "D1-27": 2,
    "D1-28": 2,
    "D1-29": 2,
    "D1-30": 2,
    "D1-31": 2,
    "D1-32": 2,
    "D1-33": 2,
    "D1-34": 2,
    "D1-35": 2,
    "D1-36": 2,
    "AP-D1-11": 2,
    "AP-D1-12": 2,
    "AP-D1-13": 2,
    "AP-D1-14": 2,
    "AP-D1-15": 2,
    "AP-D1-16": 2,
    "AP-D1-17": 2,
    "AP-D1-18": 2,
    "AP-D1-19": 2,
    "AP-D1-20": 2,
    "AP-D1-21": 2,
    "AP-D1-22": 2,
    "F1": 5,
    "F2": 5,
    "F3": 5,
    "F4": 5,
    "F5": 5,
    "F6": 4,
    "F7": 4,
    "F8": 5,
    "F9": 6
  },
  "duplicate_original_id_count": 35,
  "unresolved_records": 0,
  "topic_counts": {
    "A": 21,
    "B": 12,
    "C1": 12,
    "C2": 14,
    "C3": 16,
    "C4": 29,
    "C5": 34,
    "C6": 35,
    "D1": 120,
    "D2": 43,
    "D3": 32,
    "D4": 39,
    "E1": 51,
    "E2": 53,
    "E3": 32,
    "E4": 62,
    "E5": 61,
    "E6": 32,
    "E7": 25,
    "E8": 30,
    "F1": 5,
    "F2": 5,
    "F3": 5,
    "F4": 5,
    "F5": 5,
    "F6": 4,
    "F7": 4,
    "F8": 5,
    "F9": 6
  },
  "record_type_counts": {
    "Note": 29,
    "Rule": 557,
    "Anti-pattern": 195,
    "Procedure": 5,
    "Principle": 5,
    "Acceptance Criterion": 6
  },
  "dispositions": {
    "PRESERVED_AS_STANDALONE": 29,
    "MAPPED_TO_CANONICAL": 562,
    "PRESERVED_AS_ANTIPATTERN": 195,
    "PRESERVED_AS_PROCEDURE_OR_CRITERION": 11
  },
  "physical_lines": 1672,
  "nonblank_lines": 1483,
  "covered_nonblank_lines": 1483,
  "merged_edition_groups": 26,
  "line_number_convention": "1-based LF physical lines; U+2028 preserved within line; final unterminated line counted."
}
```

每个非空物理行被且仅被一个账本记录覆盖；空白、制表、格式均保留在 source 快照。长规则的 Agent Requirements、Exception、Acceptance Criteria、Token 表完整纳入 original_text；描述与附录分开路由。重复原始 ID 按 SRC 键保留。Needs Review 不以删掉内容解决。

“未解决记录 0”仅指解析和去向；并不代表所有运行时规则已验证。C1/C2/C3/D1.5 等章节引用属于范围引用，其中 D1.5 缺失，列入待核实。
