# Seven medicine traditions / 七大医学体系

The platform stores 1,817 herbs tagged with a `tradition`. Each tradition is described in its own
framework — do NOT force TCM terms (性味归经) onto non-TCM entries.

| Key | Name (en / zh) | Framework | Notes |
|---|---|---|---|
| `tcm` | TCM / 中医 | 四气五味、归经、升降浮沉、十八反十九畏 | ~1,455 entries incl. 中国药典 herbs. |
| `ayurveda` | Ayurveda / 阿育吠陀 | rasa (taste), virya (potency), dosha (Vata/Pitta/Kapha) | 60 entries. e.g. Curcuma longa (Haridrā). |
| `european` | European herbalism / 欧洲草药 | herb action, Commission E / EMA monographs | 68 entries. e.g. chamomile,St John's wort. |
| `kampo` | Kampo / 汉方 (日本) | 方证对应 (shō), classical formulas | 62 entries. e.g. 桂枝汤, 小柴胡汤. |
| `korean` | Korean medicine / 韩医 (韩国) | 四象体质 (Sa-sang), Korean herb names | 61 entries. |
| `miao` | Miao medicine / 苗医 | 苗族民间鲜药、外用经验 | 60 entries. |
| `folk` | Folk remedies / 民间土方 | 民间传统应用 + 谨慎提示 | 51 entries. |

## Folk-remedy wording / 土方口径

Folk entries carry a neutral prefix: "在中国、美国、日本、印度等地都有类似传统应用记录，但证据有限、
不能替代正规诊疗" — and in English the equivalent. NEVER write "officially approved by US/JP/IN".
Evidence level is always `trad` (traditional use only).

## Safety overrides / 安全覆盖

For toxic/banned substances the platform's deterministic rules override model text:
- Banned animal products: 犀角→水牛角(10x), 虎骨→狗骨/牛骨, 麝香, 熊胆, 穿山甲, etc.
- Toxic: 附子(先煎), 川乌/草乌, 马钱子, 半夏(法制), 朱砂, 雄黄(含砷), 关木通(马兜铃酸),
  水银, 砷, 蟾酥, 七叶树, 曼陀罗, 钩吻 — each with processing, dose limits, toxicity signs, and "seek care".
- Incompatibilities: 十八反十九畏.

When answering, always surface these notes verbatim and add the "educational, not medical advice" disclaimer.
