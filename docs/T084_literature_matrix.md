# Literature comparison matrix (v3)

D02-V3 · 29 December 2026 · Self-reviewed. The Chinese working record with all search strings is [T067](T067_literature.md). The [v2 matrix](T021_matrix.md) is kept unchanged.

**Research question.** When a walking-access model becomes more detailed, does it change which clinic sites are chosen, or only which of many tied plans gets picked? Do the chosen plans still perform well in scenarios set aside until the plans were fixed?

**Position.** The main methods already exist in earlier work. UrbanAccess is a local, reproducible case study in Taipei. It separates differences caused by the model from differences caused by breaking ties.

## Closest studies

"Read" states what the comparison is based on. "Not seen" applies only to the part that was read.

| # | Study | Read | Overlap with this project | Difference from this project |
|---|---|---|---|---|
| 1 | Church & Baez (2020), *Environment and Planning B* 47(6), 1014–1030. [10.1177/2399808320930241](https://doi.org/10.1177/2399808320930241) | Abstract | Finds all optimal and near-optimal plans for p-median and maximal covering problems. Direct precedent for listing tied plans. | The abstract does not mention comparing distance models or testing plans in other scenarios. |
| 2 | *Model Specification and Data Aggregation for Emergency Services Facility Location* (manuscript, 6 August 2014). [Author site](https://sites.ualberta.ca/~aingolfs/~/documents/Manuscript_-_6_Aug_14.pdf). No published version or DOI found. | Most sections of the public manuscript | Scores sites chosen by a coarse model under a finer model. Notes that wide coverage limits create many tied plans that differ under the finer model. | Main contrast is fixed versus probabilistic coverage for ambulances. Distance types were not crossed with each other. |
| 3 | Osaragi & Mesaki (2025), *AGILE: GIScience Series* 6, 8. [10.5194/agile-giss-6-8-2025](https://doi.org/10.5194/agile-giss-6-8-2025) | Public full text: abstract, introduction, method, conclusion | Finds alternative sites within a tolerance of the best value, including maximal covering. | Compares objectives. Testing plans under another access model was not seen. |
| 4 | Current & Schilling (1990), *Geographical Analysis* 22(2), 116–126. [10.1111/j.1538-4632.1990.tb00199.x](https://doi.org/10.1111/j.1538-4632.1990.tb00199.x) | Abstract | Measures the error created when demand is grouped into points. | Our comparison of village points and residential buildings is a local example of the same problem. |
| 5 | Carling et al. (2015), *Annals of Operations Research* 226(1), 89–99. [10.1007/s10479-014-1677-4](https://doi.org/10.1007/s10479-014-1677-4) | Abstract | Compares sites chosen with straight-line, network and travel-time distance. | A p-median problem in a rural region, without age groups. |
| 6 | Snyder & Daskin (2006), *IIE Transactions* 38(11), 971–985. [10.1080/07408170500469113](https://doi.org/10.1080/07408170500469113) | [Author copy](https://coral.ise.lehigh.edu/larry/files/pubs/psloc.pdf): abstract, introduction, definitions | Defines regret across several scenarios. Our measure is absolute regret, in percentage points of population. | Uses scenarios to choose sites. Here scenarios only test plans that are already fixed. |
| 7 | Snyder (2006), *IIE Transactions* 38(7), 537–554. [10.1080/07408170500216480](https://doi.org/10.1080/07408170500216480) | Abstract | Review of facility location under uncertainty. | Shows that robust location is an established field. |
| 8 | Vatsa & Jayaswal (2016), *European Journal of Operational Research* 251(2), 404–418. [10.1016/j.ejor.2015.11.025](https://doi.org/10.1016/j.ejor.2015.11.025) | Abstract, and one manuscript page in v2 | Covering model for health centres with uncertain physician supply. | Uncertainty is in staffing, not in walking access. |
| 9 | Wang et al. (2026), *Journal of Transport Geography* 132, 104581. [10.1016/j.jtrangeo.2026.104581](https://doi.org/10.1016/j.jtrangeo.2026.104581) | **Bibliographic record only** | Title indicates optimization for accessibility equity in X-minute cities. | Unknown. This paper could overlap with the equity question and must be read in full. |
| 10 | Bruno et al. (2024), *Nature Cities*. [10.1038/s44284-024-00119-4](https://doi.org/10.1038/s44284-024-00119-4) | [arXiv version](https://arxiv.org/abs/2408.03794): abstract, part of the method | Relocates services to improve 15-minute access in many cities. | Tied plans were not seen. |
| 11 | Tang et al. (2017), *Health & Place*. [10.1016/j.healthplace.2017.08.006](https://doi.org/10.1016/j.healthplace.2017.08.006) | Abstract | Older adults' access to health care in Taipei, using supply and demand flows. | Measures access and does not choose sites. Our study has no supply or use data. |

## What the search did not find

No study was found that does all of the following in one primary care case: lists every optimal plan under three access assumptions, compares age groups, and tests fixed plans on reserved scenarios. This describes a limited search. It is not evidence that no such study exists.

## Policy context, kept separate

These documents explain why the topic matters. They are not benchmarks for the results.

| Document | Check |
|---|---|
| [Healthy Taiwan cultivation programme](https://dep.mohw.gov.tw/tdu/fp-1567-82709-121.html), 2025–2029 | Official page opened. It cites population ageing and uneven distribution of health workers. |
| [Taipei comprehensive plan review](https://udd.gov.taipei/major-task/f3gxcu9-10720) | Official page opened. Public display in April 2026. |
| [Taipei Urban Planning Commission meeting](https://tupc.gov.taipei/News_Content.aspx?n=92B02A3B4E691FBE&s=C16A72025E4D542C&sms=78D644F2755ACCAA) | Official page opened. The attachment on service radius for elderly care was not checked. |

## Search record

Web search, Crossref and OpenAlex on 29 December 2026. DOIs and titles were checked against Crossref or OpenAlex. A second round the same day queried OpenAlex and Semantic Scholar for studies 1 and 9, then ran two more web searches. It found no open full text for study 1, no abstract for study 9, and no closer study:

- `"From proximity to equity" X-minute-city policies accessibility equity spatial optimization Wang Kwan abstract maximal coverage mean travel time cities`
- `multiple optimal solutions maximal covering location problem network vs Euclidean distance healthcare facility siting older adults walking speed regret robustness 2025 2026`

Subscription databases, theses and full citation chains were not searched. Studies 1, 4, 5, 7, 8 and 11 were read as abstracts only. If the full text of 1 or 9 shows the same comparison, the contribution must be narrowed.
