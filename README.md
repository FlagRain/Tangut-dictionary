# Tangut-dictionary
A Tangut dictionary

西夏文单字与词汇释义，JSON 格式，UTF-8 编码。

| 文件 | 内容 | 条数 |
| --- | --- | ---: |
| `characters.json` | 单字 | 6,074 |
| `words.json` | 词汇（两字及以上，含新增西夏佛典与学术词汇 1,209 条） | 19,849 |

两个文件都是数组，按 Unicode 码位排序，同一个字或词只出现一次。每条有三个字段：

```json
{
  "tangut": "𗀀𗻊",
  "chinese": "毒",
  "english": "poison"
}
```

## 释义中的记号

- `；` 分隔不同的义项（英文用 `;`），`、` 分隔同一义项下的近义说法。
- `【】` 里是译音字或汉语借词，不一定是字义，例如 `【魏】`。
- `[ᴀ]`、`[ʙ]` 标动词的两种词干。
- `ɴᴇɢ`、`ʟᴏᴄ`、`ᴘꜰᴠ` 等小型大写字母是语法标注缩写，用于虚字和词缀。
- 词汇释义末尾的括号标类别，例如 `（人名）`、`（地名）`、`（官名）`。

## 已知问题

`words.json` 的英文释义早期源于机器翻译；现已对佛教术语、官名／官署／封号、人名、地名、番姓、节气、诗歌名、药名／植物／矿物、星命／器名及高频明显机翻错误完成两轮系统校订（共 4,099 条），并新增经筛选校订的西夏佛典词条 1,292 条；其余一般词条如遇细微偏差仍请以中文释义为准。

## 扩展辞书与专题词库（`sources/`）

`sources/` 目录存放结构化辞书与专题词库，均采用 UTF-8 JSON 格式，未改动根目录 `characters.json` 与 `words.json`：

| 文件 | 内容 | 词头 / 条数 | 大小 |
| --- | --- | ---: | ---: |
| `sources/phonology.json` | 单字音韵与检字索引表（龚煌城 GHC、龚勋 GX 拟音、《文海》韵目、《同音》声类、李号、四角号码） | 6,175 字 | 0.8 MB |
| `sources/han_xiaomang_characters.json` | 补录整理：韩小忙《西夏文词典》单字条 | 5,819 字头 / 6,174 条 | 30.1 MB |
| `sources/han_xiaomang_words.json` | 补录整理：韩小忙《西夏文词典》复词条 | 19,035 词 | 21.5 MB |
| `sources/li_fanwen_characters.json` | 补录整理：李范文《简明夏汉字典》单字条（OCR 校录稿） | 4,420 字头 / 4,505 条 | 3.4 MB |
| `sources/buddhist_lexicon.json` | 西夏语佛教词汇库（v2.6.0 · 含 1,463 条藏文对译、823 条梵文对译） | 1,936 条 | 0.82 MB |
| `sources/verb_dictionary.json` | 西夏语动词词典（v3.5 · 含 A/B 词干交替、自他性、趋向前缀、论元框架） | 837 条 | 0.56 MB |

### 数据结构说明

- **`phonology.json`**：按 Unicode 码位升序排列的轻量单字音韵与检字表（6,175 字，0.8 MB），每条含 `tangut`、李范文编号 `li`、四角号码 `four_corner`、《同音》声类 `homophones`（1–9）、《文海》韵目 `rhyme`、龚煌城拟音 `ghc`（2005）、龚勋最新拟音 `gx`（2024.11）及 `gx2021`。
- **`han_xiaomang_characters.json` / `han_xiaomang_words.json` / `li_fanwen_characters.json`**：均为按 Unicode 码位升序排列的 JSON 数组（每行一个字头对象，同一 `tangut` 键只出现一次），形如 `{"tangut": "𗀀", "entries": [...]}`：
  - 韩小忙条目核心字段：`t`（`head` / `word`）、`rd` / `gx`（拟音）、`rh`（韵目）、`kls`（克/李/史编号）、`fc`（四角号码）、`st`（笔画）、`ct`（汉语对音）、`gs`（简释）、`sh`（字形结构）、`ph`（音韵反切）、`sp`（册页码）、`ls`（《简明夏汉字典》页码参照）、`d`（详释，含部首 `rad`、义项与例证 `sn`、复词 `cp` 等）。
  - 李范文条目核心字段：`ln`（李号）、`fc`（四角号码）、`pg`（页码）、`ph`（音韵反切）、`cn`（中文释义）、`en`（英文释义，已完成 2,607 条 OCR 校勘修复）、`ex`（文献例句）。
- **`buddhist_lexicon.json`**：顶层含统计元数据与 `entries` 数组，每条含西夏文 `t`、拟音 `gx` / `ghc`、中文释义 `zh`、分类 `cat`、译风标签 `st`（藏式意译 / 汉式音译 / 对译词组等）、藏文 `tib`、梵文 `skt`、出处 `src` 及例句 `ex`。
- **`verb_dictionary.json`**：顶层含统计元数据与 `entries` 数组，每条含 A 干 `a`（及 B 干 `b` 与交替触发条件 `trigger`）、拟音 `gxA` / `ghcA`、中英释义 `zh` / `en`、自主/非自主 `vol`、及物性 `tr`、交替类型 `cls`、论元框架 `frame` / `frameDetail`、趋向前缀 `dirs`、否定/一致统计及藏文对应 `tib`。

## 协作维护与相关项目

本仓库的西夏文词典数据由 [@FlagRain](https://github.com/FlagRain) 与 [@LeonieGUO](https://github.com/LeonieGUO) 共同协作维护，并与开源西夏语文学工作台 **[Vyutpatti](https://github.com/LeonieGUO/vyutpatti)**（[线上字词检索](https://leonieguo.github.io/vyutpatti/#lexicon)）保持词典数据双向同步更新。协作规范见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 发行包下载（Releases）

若只需轻量核心数据，可直接在 [GitHub Releases](https://github.com/FlagRain/Tangut-dictionary/releases) 下载对应压缩包：

- **`tangut-dictionary-core-*.zip`**：轻量核心包（`characters.json` + `words.json` + `sources/phonology.json`，解压前约 1 MB），适合应用集成与 NLP 工具快速接入。
- **`tangut-dictionary-full-*.zip`**：完整学术包（包含 `sources/` 全部扩展辞书与专题词库）。

## 许可协议与学术署名

- 本仓库的原创整理、校订释义、结构化索引与脚本采用 **[CC BY-SA 4.0](LICENSE)**（知识共享署名-相同方式共享 4.0 国际许可协议）发布。
- `sources/` 中的部分资料整理自现代西夏学辞书与音韵拟音成果（韩小忙《西夏文词典》、李范文《简明夏汉字典》、龚煌城 2005 拟音、龚勋 2024 拟音及已发表西夏佛典对勘研究），仅供非商业学术研究与教学参照使用；引用时请按学术规范注明原始辞书与本仓库（可使用 GitHub 侧栏 `CITATION.cff` 引用信息）。
