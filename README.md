# Tangut-dictionary
A Tangut dictionary

西夏文单字与词汇释义，JSON 格式，UTF-8 编码。

| 文件 | 内容 | 条数 |
| --- | --- | ---: |
| `characters.json` | 单字 | 6,074 |
| `words.json` | 词汇（两字及以上） | 18,042 |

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

`words.json` 的英文释义多为机器翻译，专名和官名尤其不可靠，请以中文释义为准。

## 协作维护与相关项目

本仓库的西夏文词典数据由 [@FlagRain](https://github.com/FlagRain) 与 [@LeonieGUO](https://github.com/LeonieGUO) 共同协作维护，并与开源西夏语文学工作台 **[Vyutpatti](https://github.com/LeonieGUO/vyutpatti)**（[线上字词检索](https://leonieguo.github.io/vyutpatti/#lexicon)）保持词典数据双向同步更新。
