# UrbanAccess ｜ 診所該設在哪裡？

[下載中英文互動網站](https://github.com/lhy4290/UrbanAccess_Governance/raw/refs/heads/main/portfolio/UrbanAccess-Exhibition.zip) · [英文摘要](portfolio/v3/Brief-v3.pdf) · [手機預覽](docs/T088/zh-390.png) · [English](#english)

**如果台北市大安、萬華只能新增三個服務點，換一種估計步行時間的方法，會改變選址嗎？** Iris Liu 的 UrbanAccess 研究比較直線距離、步行路網與分齡步速，在相同的 282 個候選點中選出三點，再固定位置，檢驗不同情境下誰能走到。

![UrbanAccess 首頁](docs/T088/overview.png)

下載 ZIP 並完整解壓，開啟 `portfolio/redesign/index.html`。可切換語言、人口位置及模型，自選三點，再查看壓力測試。GitHub 檔案預覽只能閱讀原始碼。

## 三個值得試的問題

- **人口放在哪裡？** 在分齡步行模型下，把各里人口由單一代表點分配到住宅建築，15 分鐘內無法到達現有診所的估計成年人數由 34,764 變為 8,313。兩者都是模擬值。
- **最佳方案只有一組嗎？** 15 分鐘時，三模型共同最佳配置在里代表點版有 8 組，住宅版有 2 組。10 分鐘時兩版都沒有。
- **模型更細就會選得更好嗎？** 固定同分選擇規則後，分齡模型相較一般路網模型，遺憾降低至少 0.5 個百分點的情境在兩版分別為 6/6 和 0/6。人口位置足以改變判定。

[核對主張與證據](docs/T088/REVIEW.md) · [研究方法](docs/V3_RESEARCH_ARCHITECTURE.md) · [原始碼](portfolio/redesign/) · [研究進度](STATUS.md) · [來源與授權](PUBLICATION.md)

## English

**Where should three additional healthcare sites go?** UrbanAccess tests how walking assumptions and the placement of residential demand change decisions in Da’an and Wanhua, Taipei. Extract the [offline exhibition](portfolio/UrbanAccess-Exhibition.zip), open `portfolio/redesign/index.html` and select EN. [Desktop preview](docs/T088/en-1440.png).

At 15 minutes, eight triples were optimal under all three models with village points, compared with two using residential buildings. With a fixed tie-breaking rule, the age-specific plan reduced regret by at least 0.5 percentage points in six of six comparisons using village points and none using residential buildings. These are modeled access estimates. Routes were checked on maps only. Speeds are assumptions, and results cannot establish actual use or health effects.

## Verification

Run `python portfolio/redesign/check.py portfolio/redesign` with Playwright, Pillow and Edge. Full provenance checks require Git history and restored raw snapshots. See [reproduction](docs/V3_REPOSITORY.md) for the original study, and [CR-026](PUBLICATION.md) for the current release. Legacy website build commands apply only at commit `40fa787`.
