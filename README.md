# UrbanAccess

**Where would you put three new clinics in Taipei?**

[Open the interactive map](https://lhy4290.github.io/UrbanAccess_Governance/) · [Read the research brief](portfolio/v3/Brief-v3.pdf) · [Download the offline site](https://github.com/lhy4290/UrbanAccess_Governance/raw/refs/heads/main/portfolio/UrbanAccess-Exhibition.zip)

A clinic across a busy road can look close on a map. If the nearest crossing is two blocks away, the walk may take longer than you expect. Would you still choose the same three sites if you had to account for that detour?

UrbanAccess is an interactive study by Iris Liu covering Taipei’s Da’an and Wanhua districts. You can choose three of 282 possible locations and see how many adults could reach a clinic within 15 minutes on foot.

[![Map of estimated walking access for older adults in Da’an and Wanhua](docs/T088/overview.png)](https://lhy4290.github.io/UrbanAccess_Governance/)

## Try it on the map

Select **EN** at the top of the page for English. Scroll to the experiments.

1. **Pick a neighborhood.** Compare straight-line distance with a walk along the street network. Then see what changes when people aged 65 and over walk more slowly.
2. **Choose three sites.** Compare your choices with a plan that puts as many adults as possible within walking distance of a clinic.
3. **Keep the sites fixed.** Shorten the walk to 13 minutes. Check the figures for all adults and for people aged 65 and over. Does the same plan work well for both groups?

## Why the starting point matters

Consider the clinics already open in the study area. Where should each walk begin? The study tried two ways of placing residents on the map.

| Starting points | Adults estimated to be more than 15 minutes from a clinic |
| --- | ---: |
| One point for everyone in each neighborhood | 34,764 |
| Residents spread across residential buildings | 8,313 |

The clinics and walking speeds stayed the same. **Changing where the walks began accounted for the entire difference between these estimates.** Neither map tells us exactly where each person lives.

That choice also changed the answer to the siting question. At 15 minutes, eight sets of three sites tied for best under all three walking models when each neighborhood had one starting point. With residential buildings, just two sets did. At 10 minutes, the models shared no winning set in either version.

The study uses registered adult population counts and assumed walking speeds. Routes were checked on maps only. The estimates say nothing about appointment availability, clinic capacity or who actually received care.

[Study methods](docs/V3_RESEARCH_ARCHITECTURE.md) · [Results](docs/T080_robustness.md) · [Data sources](control/sources.csv) · [Map credits and licensing](PUBLICATION.md)

## 中文簡介

如果只能在臺北市大安區和萬華區增設三個診療點，你會選在哪裡？[打開互動地圖](https://lhy4290.github.io/UrbanAccess_Governance/)，試著選三個位置，再把步行時間從 15 分鐘縮短到 13 分鐘，看看全體成年人和 65 歲以上居民的步行可及性如何改變。

若要離線使用，請完整解壓下載檔，再開啟 `portfolio/redesign/index.html`。
