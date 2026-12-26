# Contributing to Tangut-dictionary

感谢你参与西夏文词典的校订与建设！为保持数据整洁、可追溯且易于下游工具消费，请遵循以下协作规范。

## 协作流程（Branch → Pull Request → Merge）

1. **始终在独立分支上开发**：无论是协作者还是外部贡献者，请先从最新 `main` 切出新分支（或使用 Fork 分支），**不要直接推送到 `main`**。
   - 推荐分支命名：`fix/<topic>`、`feat/<topic>`、`docs/<topic>`、`chore/<topic>`。
2. **本地运行数据校验**：提交前运行：
   ```bash
   python3 scripts/validate_dict.py
   ```
   确保所有 JSON 文件合法、严格按 Unicode 码位升序排列、无重复字头/词头、英文释义无中文字符或中文标点、单文件体积低于 50 MB。
3. **提交 Pull Request**：在 PR 说明中简要列出修改范围、学术或辞书依据，确认 GitHub Actions 校验通过后再合并进 `main`。

## 数据格式与记号规范

- `characters.json` 与 `words.json` 均为 UTF-8 JSON 数组（2 格缩进），按 `tangut` 的 Unicode 码位升序排列，同一字头或词头仅出现一次。
- 中文释义沿用 `README.md` 约定的记号：`；` 分隔不同义项、`、` 分隔近义说法、`【】` 标译音字/汉语借词、`[ᴀ]`/`[ʙ]` 标动词词干、末尾全角括号标专名类别（如 `（人名）`、`（地名）`、`（官名）`、`（番姓）`）。
- 英文释义应简洁准确，不同义项以 `; ` 分隔，专名与官名首字母大写，不得混入中文字符或全角标点；佛教术语可在必要时括号注明梵文 IAST（如 `(Skt. dāna)`）。

## 与 Vyutpatti 的双向同步

本仓库与 [Vyutpatti](https://github.com/LeonieGUO/vyutpatti) 保持词典数据双向同步：新增的佛教术语、动词标注、辞书校勘或英文释义修订均可通过 PR 双向合入。
