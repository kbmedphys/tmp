# ヘッジ指標の提案

**User:** Anonymous  
**Created:** 12/12/2026 17:21:16  
**Updated:** 12/12/2026 17:38:46  
**Exported:** 12/13/2026 22:19:49  
**Link:** [https://chatgpt.com/c/6b1d03f8-8da4-83ec-b8f2-3d5d5d1fb75a](https://chatgpt.com/c/6b1d03f8-8da4-83ec-b8f2-3d5d5d1fb75a)  

## Response:
2026/12/12 17:26:01 · gpt-6-pro

DDCの原典と、テールヘッジの効果をコスト込みで比較した研究を調べます。短期急落と長期下落のどちらに強いかが、総合点からどこまで読み取れるかも検討します。

ご提案に近い既存指標が見つかりました。Credit Suisseの「Tail-to-Carry Ratio」は、下落イベント1回の利益で平常時のコストを何年分賄えるかを示します。今回はこの指標を短期・長期に拡張し、スプレッドシート作成とファイル保存のスキルを使って、手元のDDCを入力できる比較表も用意します。

Morgan Stanleyの公開資料では、DDCは下落損失のカバー率で、固定比率の先物ショートでも高くなります。そこで、実際に損失をどれだけ抑えたかと、デルタを動かしたことでどれだけ上乗せできたかを分けて評価します。比較表では、短期と長期の重みを変えたときに順位がどう動くかも確認できるようにします。

架空の例で試すと、短期・長期を単純平均した場合に同点になる2戦略でも、苦手な局面を重く見ると差が出ます。一方、保護額が小さくてもコストが極端に低ければ比率は高くなるので、最低限のカバー率を設定できるようにしました。

比較表で、短期の重みを75%に固定した場合と、25〜75%の範囲で評価した場合に、想定どおり順位が入れ替わることを確認しました。コストがゼロやマイナスの戦略は比率の順位から外し、全候補を金額ベースで比べられる列も設けました。

> **50件のウェブサイトを検索しました**
>
> 
>
> **環境と日本語フォントを確認する**
>
>
> **確認した環境設定とスプレッドシート作成・品質ガイド**
>
> 
>
> **Refining weighted score design**
>
> Refining weighted score design
>
> **重み付きスコア設計を改良した**
>
> 
>
> **Designing the diff score**
>
> Designing the diff score
>
> **設計した差分スコア**
>
> 
>
> **Defining workbook layout**
>
> Defining workbook layout
>
> **Mapping workbook inputs**
>
> Mapping workbook inputs
>
> **定義済みブックレイアウトと入力項目を整理しました**
>
> 
>
> **38件のウェブサイトを検索しました**
>
> 
>
> **ヘッジ効率比較スプレッドシート作成**
>
>
> **Preparing one-cell conditional formatting**
>
> Preparing one-cell conditional formatting
>
> **準備した1セル条件付き書式**
>
> 
>
> **ヘッジ効率比較シートを作成しExcelとPDF出力を検証**
>
> 
>
> **Finalizing compact column K**
>
> Finalizing compact column K
>
> **確定したK列の簡潔な内容**
>
> 
>
> **ヘッジ効率比較スプレッドシート作成**
>
>
> **作成したヘッジ効率比較表と計算ロジックを検証しPDF変換を確認**
>
> 
>
> **作成したヘッジ効率分析ファイル**
>
> 
>
> **Excelファイルのメタデータ設定**
>
>
> **Excelファイルのメタデータを設定した**
>
> 
>
> 8m 55s考えました

調査した結果、今回の戦略には、**Credit Suisseが提案した「Tail-to-Carry Ratio」をベースに、Morgan Stanleyの期間別DDCを組み合わせる方法**が最も適していると考えます。

さらに、短期・長期のいずれか一方にしか有効でない戦略をどう評価するかという点まで考慮すると、単純な加重平均よりも、両期間に対する頑健性を考慮した指標にすることを推奨します。

既存のバックテスト結果を入力して比較できるExcelも作成しました。

[Hedge_Efficiency.xlsx](sandbox:/workspace/scratch/10909e0bc535/outputs/hedge_ddc/Hedge_Efficiency.xlsx)

短期DDC・長期DDC・年率キャリーコストを入力すると、総合評価、順位、得意な下落期間、コストの予算内外が計算されます。初期値は説明用の仮想データです。

---

# 1. 文献・実務家のリサーチ結果

今回の目的に近い文献を、関連性の高い順に整理しました。

| 文献・機関 | 評価指標・アプローチ | 今回の適合度 |
|---|---|---|
| Credit Suisse（2014） | Tail-to-Carry Ratio | ★★★★★ |
| Jabłecki et al.（2026） | Hedge Efficiency | ★★★★★ |
| Morgan Stanley（2026） | Drawdown Coverage | ★★★★★ |
| S&P DJI・Nexus等（2023） | Cost/Protection Ratio | ★★★★★ |
| Flint et al.（2021） | 現金配分との相対的なヘッジ効率 | ★★★★★ |
| Lin（2013） | 最大DD・CVaR改善幅／ヘッジコスト | ★★★★☆ |
| PIMCO（2019） | 下方コンベクシティの回帰推定 | ★★★★☆ |
| Milliman（2025） | Hedge Cost-to-Protection Ratio | ★★★★☆ |
| AQR（2020、2021） | Fast vs. Slow Protection | ★★★★☆ |
| Newfound Research（2020、2023） | ラダー化・リバランスタイミング依存性 | ★★★★☆ |

適合度は今回の目的に対する私の評価です。

## 1.1 Credit Suisse - Tail-to-Carry Ratio

**今回のアイデアと最も直接的に一致する先行研究です。**

Bourgois & Tom（2014）の *Tails, You Lose: The Anatomy and Usage of a Tail-Hedging Index* では、テールヘッジ戦略の有効性を以下の指標で評価しています。

$$
\boxed{
TCR_i=
\frac{
\mathbb{E}[R_i^{H}\mid \mathrm{Tail\ Event}]
}{
-\mathrm{Annualized\ Carry}_i
}
}
$$

- 分子はテールイベント発生時の平均ヘッジリターン
- 分母は平常時の年率ネガティブキャリーの大きさ

この指標の優れている点は、**1回の下落イベントによって、何年分のヘッジコストを回収できるか**という経済的な解釈が可能なことです。

同論文では、動的なテールヘッジ指数と常時ヘッジを行う指数について、以下の比較を行っています。

| 指標 | Dynamic Tail | Tail Hedge |
|---|---:|---:|
| テールイベント時平均収益 | 19.9% | 26.2% |
| 年率キャリー | -5.2% | -22.5% |
| **Tail-to-Carry Ratio** | **3.8年** | **1.2年** |

最大のヘッジ収益を獲得する戦略と、費用対効果に優れる戦略が異なることを示す事例です。([etf.com](https://www.etf.com/docs/magazine/2/2014_243.pdf?utm_source=chatgpt.com), [etf.com](https://www.etf.com/docs/magazine/2/2014_243.pdf?utm_source=chatgpt.com))

[原典：Journal of Indexes, May/June 2014、p.33](https://www.etf.com/docs/magazine/2/2014_243.pdf#page=35)

## 1.2 Jabłecki et al.（2026）- Hedge Efficiency

今回の戦略パラメータの比較という観点では、こちらも非常に参考になります。

ワルシャワ大学のセミナーで発表された *Carry, Convexity and Reliability - Navigating Tail Risk Hedging Dilemmas* では、テールヘッジを以下の3要素で整理しています。

- **Carry**：ヘッジを維持するためのコスト
- **Convexity**：ストレス時のペイオフ
- **Reliability**：必要な局面で実際にヘッジが機能する確度

その上で、次の指標を明示的に提案しています。

$$
\boxed{
\mathrm{Hedge\ Efficiency}
=
\frac{\mathbb{E}[\mathrm{Hedge\ P\&L}\mid\mathrm{Tail\ Event}]}
{\mathrm{Carry}}
}
$$

検証しているパラメータも今回の目的に非常に近いです。

| 項目 | 検証内容 |
|---|---|
| 原資産 | S&P500 |
| オプション満期 | 60～720日 |
| ストライク | 10～50デルタ |
| 下落評価期間 | 1日、1週間、1か月、1四半期 |
| コスト | ローリングプットの年率Theta |
| その他 | 部分的なデルタヘッジによるβ調整 |

実際のオプションを用いた研究であり、先物デルタ複製の場合にはコストの定義を変更する必要がありますが、評価の枠組みはそのまま応用できます。([qfrg.wne.uw.edu.pl](https://qfrg.wne.uw.edu.pl/seminars/65-carry-convexity-and-reliability-navigating-tails-risk-hedging/?utm_source=chatgpt.com), [qfrg.wne.uw.edu.pl](https://qfrg.wne.uw.edu.pl/wp-content/uploads/2026/02/qfrg_trh.pdf?utm_source=chatgpt.com#page=14), [qfrg.wne.uw.edu.pl](https://qfrg.wne.uw.edu.pl/wp-content/uploads/2026/02/qfrg_trh.pdf?utm_source=chatgpt.com#page=14))

[原典：Perspectives on Tail Risk Hedging、特にpp.11-15](https://qfrg.wne.uw.edu.pl/wp-content/uploads/2026/02/qfrg_trh.pdf#page=14)

## 1.3 Morgan Stanley - Drawdown Coverage

確認できたMorgan Stanleyの2026年5月29日付レポート *A New Paradigm for Risk Mitigation Portfolio Overlays* では、DDCを **Drawdown Coverage** と呼んでいます。

Exhibit 3に記載されている定義は、

$$
DDC_{i,h}
=
-\frac{\displaystyle\sum_{t\in\mathcal T_h}r_{i,t}^{(h)}}
{\displaystyle\sum_{t\in\mathcal T_h}r_{B,t}^{(h)}}
$$

$$
\mathcal T_h
=
\left\{t:r_{B,t}^{(h)}<-\sigma_h\right\}
$$

です。

日次と63営業日のDDCを使用し、戦略の下落応答性を分類しています。

さらに、キャリーを改善させたFirst Responders戦略は、日次の応答性が低下する一方、63営業日の応答性が改善するという結果も示されています。今回の問題意識に非常に近い内容です。([macrominds.org](https://macrominds.org/wp-content/uploads/Macro_Minds_Conference_A_New_Paradigm_for_Risk_Mitigation_Portfolio_Overlays_20260529.pdf?utm_source=chatgpt.com#page=3), [macrominds.org](https://macrominds.org/wp-content/uploads/Macro_Minds_Conference_A_New_Paradigm_for_Risk_Mitigation_Portfolio_Overlays_20260529.pdf?utm_source=chatgpt.com#page=6))

[原典：Morgan Stanley Research、Exhibits 3、4、12、13](https://macrominds.org/wp-content/uploads/Macro_Minds_Conference_A_New_Paradigm_for_Risk_Mitigation_Portfolio_Overlays_20260529.pdf#page=3)

## 1.4 その他の有力な文献

| 文献 | 研究内容・今回への示唆 |
|---|---|
| [S&P DJI et al. - Beyond Volatility（2023）](https://www.spglobal.com/spdji/en/documents/research/research-beyond-volatility-a-new-way-to-look-at-risk-managed-index-strategy-performance.pdf#page=28) | 上昇時の機会損失と下落時の保護を比較するCost/Protection Ratioを提案。先物によるプット複製を含む戦略も検証。([spglobal.com](https://www.spglobal.com/spdji/en/documents/research/research-beyond-volatility-a-new-way-to-look-at-risk-managed-index-strategy-performance.pdf?utm_source=chatgpt.com), [nexusrisk.com](https://nexusrisk.com/documents/white-papers/Beyond%20Volatility%20-%20A%20New%20Way%20to%20Look%20at%20Risk%20Managed%20Index%20Strategy%20Performance.pdf?utm_source=chatgpt.com#page=28)) |
| [Flint et al. - Managing Tail Risk Part I（2021）](https://www.researchgate.net/publication/350696797_Managing_Tail_Risk_Part_I_Option-Based_Hedging) | ラダー化したプットの保護効果とリターン低下を、それぞれ等価な現金配分に換算して効率を評価。([researchgate.net](https://www.researchgate.net/publication/350696797_Managing_Tail_Risk_Part_I_Option-Based_Hedging?utm_source=chatgpt.com), [researchgate.net](https://www.researchgate.net/publication/350696797_Managing_Tail_Risk_Part_I_Option-Based_Hedging?utm_source=chatgpt.com)) |
| [Lin - Effective and Cost-Efficient Volatility Hedging（2013）](https://www.efmaefm.org/0efmameetings/efma%20annual%20meetings/2013-Reading/papers/EFMA2013_0350_fullpaper.pdf) | 最大ドローダウンやCVaRの改善幅を実効ヘッジコストで除する指標を提案。式（26）（28）。([efmaefm.org](https://www.efmaefm.org/0efmameetings/efma%20annual%20meetings/2013-Reading/papers/EFMA2013_0350_fullpaper.pdf?utm_source=chatgpt.com#page=7), [efmaefm.org](https://www.efmaefm.org/0efmameetings/efma%20annual%20meetings/2013-Reading/papers/EFMA2013_0350_fullpaper.pdf?utm_source=chatgpt.com#page=7)) |
| [PIMCO - A Theoretical Framework for Equity-Defensive Strategies（2019）](https://www.pimco.com/us/en/documents/ec069a01c89f024f95cb3ffd09df2e8abf2bf7833bd7590cfd5f00a55912b90e6a12db31fa6e35d1b9e0449f2c02e193?app=dot) | 上昇側と下落側で異なる二次回帰係数を推定。線形βとコンベクシティを分離。([pimco.com](https://www.pimco.com/us/en/documents/ec069a01c89f024f95cb3ffd09df2e8abf2bf7833bd7590cfd5f00a55912b90e6a12db31fa6e35d1b9e0449f2c02e193?app=dot&utm_source=chatgpt.com#page=2)) |
| [Milliman - Managed Risk Investment Solutions（2025）](https://www.milliman.com/en/insight/managed-risk-investment-solutions-case-study-fund-performance) | S&P DJIの指標を改良し、Hedge Cost-to-Protection Ratioを提案。([media.milliman.com](https://media.milliman.com/v1/media/edge/images/millimaninc5660-milliman6442-prod27d5-0001/media/Milliman/PDFs/2025-Articles/7-15-25_Managed-risk-investment-solutions.pdf?utm_source=chatgpt.com#page=4)) |
| [AQR - Portfolio Protection? It's a Long (Term) Story（2021）](https://www.aqr.com/Insights/Research/Journal-Article/Portfolio-Protection-Its-a-Long-Term-Story) | 評価期間ごとの下位5%の市場環境における平均超過収益とヒット率を比較。([images.aqr.com](https://images.aqr.com/-/media/AQR/Documents/Journal-Articles/Portfolio-Protection-Its-a-Long-Term-Story.pdf?utm_source=chatgpt.com#page=7)) |
| [Newfound Research - Tail Hedging（2020）](https://blog.thinknewfound.com/2020/06/tail-hedging/) | 3か月プットを開始月の異なる3ポートフォリオに分散する実装を検証。([blog.thinknewfound.com](https://blog.thinknewfound.com/2020/06/tail-hedging/?utm_source=chatgpt.com)) |
| [Investcorp-Tages - Put Replication（2025）](https://www.investcorptages.com/wp-content/uploads/2025/12/Investcorp-Tages-Put-Replication-Note-2025-12-1.pdf) | 今回と同様の先物によるプットデルタ複製を解説。複数満期・ストライク分散、ギャップリスク、反発時の利益吐き出しなどを扱う。([investcorptages.com](https://www.investcorptages.com/wp-content/uploads/2025/12/Investcorp-Tages-Put-Replication-Note-2025-12-1.pdf?utm_source=chatgpt.com#page=2)) |

---

# 2. 今回提案する評価指標

先行研究を踏まえ、以下の5つを候補として提案します。

| 候補 | 指標 | 評価するもの | 推奨度 |
|---|---|---|---|
| ① | 加重平均DDC／Carry | 平均的な下落保護効率 | ★★★★☆ |
| ② | 複数期間のTail-to-Carry Ratio | 1回の下落で回収できるコスト年数 | ★★★★★ |
| ③ | 頑健性を考慮したTail-to-Carry Ratio | 短期・長期の両方に対する保護効率 | ★★★★★ |
| ④ | Downside Convexity／Carry | デルタ調整による非線形な保護効率 | ★★★★☆ |
| ⑤ | Conditional Expected Drawdown改善幅／Carry | ポートフォリオ全体のDD抑制効率 | ★★★★☆ |

以下の期間統合方法は、先行研究をベースとした今回独自の提案です。

## 候補① 加重平均DDC／Carry

最もシンプルな方法です。

$$
\boxed{
S_i^{(1)}
=
\frac{
w_S DDC_{i,S}+w_L DDC_{i,L}
}{C_i}
}
$$

ここで、

- $DDC_{i,S}$ は短期DDC
- $DDC_{i,L}$ は長期DDC
- $C_i$ は年率ネガティブキャリーの大きさ（正値）
- $w_S+w_L=1$

とします。

短期・長期を等しく重視する場合は、

$$
S_i^{(1)}
=
\frac{DDC_{i,S}+DDC_{i,L}}{2C_i}
$$

となります。

既存の分析結果からすぐに計算できる点がメリットです。

ただし、次の2戦略が同じ評価になります。

| 戦略 | 短期DDC | 長期DDC | 年率コスト |
|---|---:|---:|---:|
| A | 50% | 10% | 1% |
| B | 30% | 30% | 1% |

両期間に対して安定的な保護を求める場合、Bに高い評価を与えたいところです。

また、DDCは損失カバー率なので、この比率の経済的な解釈には工夫が必要です。

---

## 候補② 複数期間のTail-to-Carry Ratio

**経済的な説明のしやすさを重視する場合の第一候補です。**

短期・長期の下落イベントにおける原資産の平均損失率を、それぞれ $d_S,d_L$ とします。いずれも正値です。

各期間の平均ヘッジ効果を、

$$
B_{i,S}=d_S DDC_{i,S}
$$

$$
B_{i,L}=d_L DDC_{i,L}
$$

と定義します。

Morgan Stanley型のDDCを使用し、同じイベント集合で平均損失率を計算していれば、これは平均ヘッジリターンに一致します。

したがって、

$$
\boxed{
S_i^{(2)}
=
\frac{
w_SB_{i,S}+w_LB_{i,L}
}{C_i}
}
$$

と定義できます。

### 計算例

| 項目 | 短期 | 長期 |
|---|---:|---:|
| 原資産の平均下落幅 | 5% | 20% |
| DDC | 20% | 40% |
| ヘッジによる損失軽減幅 | 1% | 8% |

年率キャリーコストを1.5%、ウェイトを50%ずつとすると、

$$
S^{(2)}
=
\frac{0.5\times1\%+0.5\times8\%}{1.5\%}
=\boxed{3.0\text{年}}
$$

となります。

平均的な下落イベント1回で、平常時のヘッジコスト3年分を賄えるという意味になります。

ただし、下落イベントの発生頻度を考慮した期待収益率とは異なります。

---

## 候補③ 頑健性を考慮したTail-to-Carry Ratio【最も推奨】

今回のように、想定満期・ラダー本数・ストライクの違いを比較するのであれば、こちらが最も適していると考えます。

将来発生する下落イベントが短期型か長期型かは、事前には分かりません。

そこで、短期イベントに対する評価ウェイトを一定の範囲で変化させ、その中で最も低くなるヘッジ効率を採用します。

$$
\boxed{
S_i^{(3)}
=
\frac{
\displaystyle\min_{w\in[\underline w,\overline w]}
\left[
wB_{i,S}+(1-w)B_{i,L}
\right]
}{C_i}
}
$$

例えば、短期ウェイトを25～75%の範囲とすると、解析的に次の式になります。

$$
\boxed{
S_i^{(3)}
=
\frac{
\frac{B_{i,S}+B_{i,L}}{2}
-
0.25|B_{i,S}-B_{i,L}|
}{C_i}
}
$$

すなわち、

$$
\frac{
\text{平均保護効果}
-
\text{期間による保護効果の偏りへのペナルティ}
}{
\text{年率キャリーコスト}
}
$$

という構造です。

### この指標のメリット

- 短期と長期の両方に有効な戦略を高く評価できる
- 片方の期間でしか機能しない戦略にペナルティを与えられる
- 保護効果が負になるケースも評価できる
- 単位が「年」なので説明しやすい
- ウェイトの設定によって運用目的を反映できる

### ウェイトの設定方法

| 運用目的 | 短期ウェイトの範囲 |
|---|---:|
| 短期急落を最重視 | 75～100% |
| 短期をやや重視 | 50～75% |
| 平均的な効果を重視 | 50%固定 |
| **短期・長期の双方への頑健性を重視** | **25～75%** |
| 長期下落を重視 | 0～25% |
| 最も苦手な下落への耐性を重視 | 0～100% |

0～100%に設定すると、

$$
S_i^{(3)}
=
\frac{\min(B_{i,S},B_{i,L})}{C_i}
$$

となり、最も保守的な評価になります。

### 戦略比較のイメージ

以下は、下落速度による違いを評価するため、短期・長期ともに原資産が10%下落するケースを想定した仮想例です。

| 戦略 | 短期DDC | 長期DDC | 年率コスト | 単純平均TCR | 頑健性考慮TCR |
|---|---:|---:|---:|---:|---:|
| A：短期型 | 50% | 10% | 1.00% | 3.00年 | 2.00年 |
| B：バランス型 | 30% | 30% | 1.00% | 3.00年 | **3.00年** |
| C：長期型 | 10% | 50% | 0.80% | **3.75年** | 2.50年 |
| D：低コスト型 | 5% | 5% | 0.10% | 5.00年 | 5.00年 |

A～Cでは、単純平均でCが最も優れている一方、頑健性を考慮するとBが最も優れています。

ここで重要なのがDの存在です。コストが非常に低いため、実際の保護が弱くても高い評価になります。

この問題には後述する最低保護水準を設定する方法が有効です。

---

## 候補④ Downside Convexity／Carry

金融工学的には、こちらも非常に興味深い指標です。

特に今回のような動的デルタ複製戦略では、**単に先物ショートを保有していることで得られる保護と、動的にデルタを変更することによる保護を分離する必要があります。**

例えば、常に原資産の30%を先物ショートしていれば、ベーシス等を無視するとDDCはおおむね30%になりますが、コンベクシティはゼロです。

PIMCO（2019）が採用している回帰モデルを応用します。([pimco.com](https://www.pimco.com/us/en/documents/ec069a01c89f024f95cb3ffd09df2e8abf2bf7833bd7590cfd5f00a55912b90e6a12db31fa6e35d1b9e0449f2c02e193?app=dot&utm_source=chatgpt.com#page=2))

各評価期間 $h$ について、

$$
\begin{aligned}
R_{i,t}^{H,(h)}
=&\ \alpha_{i,h}+\beta_{i,h}R_{B,t}^{(h)}\\
&+\frac12\gamma_{i,h}^{-}
\left(R_{B,t}^{(h)}\right)^2
\mathbf{1}_{R_{B,t}^{(h)}<0}\\
&+\frac12\gamma_{i,h}^{+}
\left(R_{B,t}^{(h)}\right)^2
\mathbf{1}_{R_{B,t}^{(h)}\geq0}\\
&+\varepsilon_{i,t}
\end{aligned}
$$

を推定します。

| 係数 | 意味 |
|---|---|
| $\alpha$ | 市場リターンで説明されない定数項 |
| $\beta$ | 線形な株式エクスポージャー |
| $\gamma^-$ | 下落側のコンベクシティ |
| $\gamma^+$ | 上昇側のコンベクシティ |

その上で、評価したい下落幅 $d_h$ を設定し、

$$
\boxed{
S_i^{(4)}
=
\frac{
\displaystyle\sum_h w_h
\frac12\gamma_{i,h}^{-}d_h^2
}{C_i}
}
$$

とします。

この指標は、キャリーコスト1単位当たり、下落時にどれだけ非線形な追加利益を獲得できるかを評価します。

### 今回の戦略における重要性

例えば、ATMに近いストライクを選択すると、平常時から先物ショート比率が大きくなる可能性があります。

DDCが改善していても、その原因が以下のどちらかを確認する必要があります。

- 初期デルタの絶対値が大きい
- 下落に伴うデルタの変化が効果的に機能している

戦略の構造そのものを研究する際には、この分解が有効です。

なお、ここで推定する $\gamma^-$ は統計的なリターンの曲率であり、Black-Scholesモデルの瞬間的なGammaとは区別します。

---

## 候補⑤ Conditional Expected Drawdown改善幅／Carry

実際のポートフォリオに組み入れた際の下落抑制を最重視する場合の候補です。

Goldberg & Mahmoud（2017）は、最大ドローダウンの分布のテール平均をConditional Expected Drawdown（CED）として定義しています。リターンの系列相関に対する感応度がある点も特徴です。([edoc.unibas.ch](https://edoc.unibas.ch/entities/publication/dccfc907-d487-4f9a-a1a6-243192eb9d5b?utm_source=chatgpt.com))

$$
CED_{\alpha,h}
=
ES_\alpha(MDD_h)
$$

最大ドローダウンを正の損失額として扱い、各期間の改善幅を、

$$
\Delta CED_{i,h}
=
CED_{\alpha,h}(B)
-
CED_{\alpha,h}(B+H_i)
$$

と定義します。

これをコストで除します。

$$
\boxed{
S_i^{(5)}
=
\frac{
\displaystyle\sum_h w_h\Delta CED_{i,h}
}{C_i}
}
$$

例えば、

- 5営業日
- 21営業日
- 63営業日
- 126営業日
- 252営業日

の各ローリング期間で最大DDの分布を作り、そのワースト5%の平均改善幅を評価できます。

DDCが原資産の下落に対するヘッジ戦略の応答性を評価するのに対し、こちらはヘッジ後ポートフォリオの最大損失が実際にどれだけ軽減されたかを直接評価できます。

---

# 3. 今回の先物デルタ複製戦略で特に注意すべき点

## 3.1 キャリーコストの定義

今回の戦略では実物プットを購入していないため、Thetaをそのままキャリーコストにすることには問題があります。

日次の先物オーバーレイの損益を、

$$
r_{i,t}^{H}
=
\frac{q_{i,t-1}M(F_t-F_{t-1})}{NAV_{t-1}}
-TC_{i,t}
$$

とします。

- $q_{i,t-1}$ は前日時点の符号付き先物保有枚数
- $M$ は先物の取引乗数
- $TC$ は純資産対比の売買コスト

実際にはロール損益、証拠金・資金調達に伴う増分損益も含めます。

キャリーの定義には以下の候補があります。

| 定義 | 計算方法 | 特徴 |
|---|---|---|
| 全期間キャリー | $-252E[r^H]$ | 長期的な収益低下を評価 |
| **平常時キャリー** | $-252E[r^H\mid\mathrm{Normal}]$ | 保険を維持する費用を評価 |
| 上昇時キャリー | $-252E[r^H\mid r_B>0]$ | 上昇相場の機会損失を評価 |
| β調整後キャリー | 線形βを控除した損益の年率換算 | 動的調整の費用を評価 |

私なら、主指標には**平常時キャリー**を採用します。

$$
\boxed{
C_i=-252
\mathbb{E}\left[
r_{i,t}^{H}
\mid t\notin\mathcal T_{\mathrm{crisis}}
\right]
}
$$

全期間キャリーを使うと、下落時に利益を上げる戦略は分子が増加すると同時に分母も小さくなります。危機時の利益を二重に高く評価しやすいためです。

平常時は全戦略で共通の、原資産から定義した危機期間外とします。通常の小幅下落や往復相場は残し、デルタ調整に伴う損失も反映させます。

## 3.2 同じ下落幅で下落速度を比較する

今回の研究で、私が最も重視したい点です。

例えば1日DDCと63日DDCを比較した場合、通常は下落期間だけでなく下落幅自体も大きく異なります。

このため、ストライクの深さによる影響と下落速度による影響が混在します。

また、63日間の下落イベントに、実際には最終日の急落だけで大きく下げたケースが含まれる可能性があります。

そこで、以下のような評価マトリクスを作ることを推奨します。

| 下落幅＼下落期間 | 1日 | 5日 | 21日 | 63日 | 126日 |
|---|---:|---:|---:|---:|---:|
| -5% | DDC | DDC | DDC | DDC | DDC |
| -10% | DDC | DDC | DDC | DDC | DDC |
| -15% | DDC | DDC | DDC | DDC | DDC |
| -20% | DDC | DDC | DDC | DDC | DDC |
| -30% | DDC | DDC | DDC | DDC | DDC |

ヒストリカルデータだけで観測できない部分は、ストレスシナリオで補完します。

例えば、同じ累積-10%でも、

- 1日のギャップダウン
- 5日間の連続下落
- 21日間の緩やかな下落
- 63日間の反発を伴う下落
- 126日間の高ボラティリティを伴う下落

を別々に評価します。

この際、実際のロールルール、残存満期、ストライク更新ルールを維持したまま計算することが重要です。

AQRも急落と長期間のピーク・トゥ・トラフの下落を分けて評価しており、オプションの満期・ストライクと下落のタイミングが一致しない問題を指摘しています。([images.aqr.com](https://images.aqr.com/-/media/AQR/Documents/Insights/White-Papers/AQR-Tail-Risk-Hedging-Contrasting-Put-and-Trend-Strategies.pdf?utm_source=chatgpt.com#page=8))

## 3.3 日次DDCは事前のショート比率に強く依存する

先物を日次でリバランスする戦略の場合、ベーシスとコストを無視すると、

$$
r_{i,t}^{H}\simeq-h_{i,t-1}r_{B,t}
$$

となります。ここで $h$ は正値で表した先物ショート比率です。

したがって、

$$
DDC_{i,1D}
\simeq
\frac{
\sum_{t\in\mathcal T}
h_{i,t-1}|r_{B,t}|
}{
\sum_{t\in\mathcal T}|r_{B,t}|
}
$$

です。

つまり、日次DDCは概ね**急落直前のショート比率を下落幅で加重平均したもの**になります。

これは今回のプット複製にとって非常に重要です。

急落後にデルタの絶対値が大きくなっても、その調整は既に発生した下落を保護できません。先物による動的複製のギャップリスクは、Atlanta Fedのポートフォリオインシュランスに関する研究でも明示されています。([fraser.stlouisfed.org](https://fraser.stlouisfed.org/files/docs/publications/frbatlreview/pages/67082_1985-1989.pdf?utm_source=chatgpt.com#page=12))

そのため、1日と5日を別々に評価することを推奨します。

## 3.4 ラダー化は平均効率に加えて開始日依存性も評価する

Newfound ResearchのHoffstein（2023）は、同じ3か月のプットスプレッドカラーでも、リバランススケジュールだけが異なる実装間で、年率400bp以上のトラッキングエラーが発生したと報告しています。([blog.thinknewfound.com](https://blog.thinknewfound.com/2023/01/the-hidden-cost-in-costless-put-spread-collars-rebalance-timing-luck/?utm_source=chatgpt.com))

今回も、ラダー化の価値は平均ヘッジ効率以外に、スタートタイミングによるばらつきの低減にも表れる可能性があります。

これを総合指標に反映するなら、

$$
S_i^{\mathrm{Ladder}}
=
Q_{25\%}\left(S_{i,k}^{(3)}\right)
$$

とする方法も考えられます。

$k$ はロール開始日を変更したバックテストのパターンです。

開始日別スコアの下位25%分位を採用することで、特定のロール日に依存せず保護を実現できる戦略を高く評価できます。

---

# 4. コンベクシティ／キャリー型指標の問題と対処方法

## 問題① キャリーがゼロに近い戦略が過大評価される

例えば、

| 戦略 | 下落時保護 | 年率コスト | TCR |
|---|---:|---:|---:|
| A | 5.0% | 1.0% | 5年 |
| B | 0.5% | 0.05% | 10年 |

Bが高く評価されますが、ポートフォリオ全体への保護効果は小さくなります。

この問題に対しては、最低DDCの制約を設けます。

$$
\begin{aligned}
\max_i\quad &S_i^{(3)}\\
\mathrm{s.t.}\quad
&DDC_{i,S}\geq DDC_S^{\min}\\
&DDC_{i,L}\geq DDC_L^{\min}
\end{aligned}
$$

あるいは、すべての戦略を同じキャリー予算に調整して比較する方法も有効です。ただし、先物ショート比率やレバレッジの上限を設け、コストも再計算する必要があります。

## 問題② ポジティブキャリーの場合に指標が破綻する

この場合は、比率型に代わる**差分型の評価指標**が有効です。

$$
\boxed{
S_i^{\mathrm{Net}}
=
B_i^{\mathrm{Robust}}-\tau C_i
}
$$

$\tau$ は下落イベントが発生するまでに負担する平常時コストの年数です。

例えば、平常時2年分のコストを考慮する場合、

$$
S_i^{\mathrm{Net}}
=
B_i^{\mathrm{Robust}}-2C_i
$$

となります。

| 戦略 | 保護効果 | 年率コスト | 2年分控除後 |
|---|---:|---:|---:|
| A | 5.0% | 1.0% | 3.0% |
| B | 0.5% | 0.05% | 0.4% |
| C | 3.0% | -0.2% | 3.4% |

この指標には、コストがゼロ近傍でも安定し、ポジティブキャリーの評価もできるというメリットがあります。

**キャリーの符号が戦略間で異なる場合には、こちらを全戦略共通のランキング指標にする方が適切です。**

---

# 5. 最終的に推奨する評価方法

私なら、今回の研究では次の評価体系を採用します。

## メイン指標

$$
\boxed{
\mathrm{Score}_i
=
\frac{
\displaystyle
\frac{d_S DDC_{i,S}+d_L DDC_{i,L}}{2}
-\lambda
\left|d_S DDC_{i,S}-d_L DDC_{i,L}\right|
}{
\displaystyle-\mathrm{Carry}_{i,\mathrm{Normal}}
}
}
$$

初期設定は以下を提案します。

| パラメータ | 初期設定案 |
|---|---|
| 短期評価期間 | 1日・5日 |
| 長期評価期間 | 63日・126日 |
| 中間評価期間 | 21日を感応度分析に使用 |
| 下落幅 | 共通下落幅10%でのストレス評価とヒストリカル評価を別々に実施 |
| Carry | 危機期間を除く年率先物オーバーレイ損益 |
| $\lambda$ | 0.25 |
| 最低DDC | 短期・長期とも10%を仮置き |
| ラダー評価 | 開始日別スコアの下位25%分位も検証 |

$\lambda=0$ なら単純平均、$\lambda=0.5$ なら最も苦手な期間の保護効果のみを評価します。

## 一覧での表示方法

総合スコアだけから短期型と長期型を一意に識別することはできません。短期DDCと長期DDCを入れ替えた場合、対称的な評価関数では同じ点数になるためです。

そこで、数値としては1指標に集約し、**同じセルに得意な期間とキャリー予算の判定を付与する**方法を推奨します。

| 想定満期 | ストライク | ラダー | 総合評価の表示例 |
|---|---:|---:|---|
| 1M | 100% | 1本 | 2.00年　短期　予算超 |
| 3M | 95% | 3本 | **3.00年　同率　予算内** |
| 6M | 90% | 6本 | 2.50年　長期　予算内 |
| 12M | 85% | 12本 | 最低保護水準未達 |

※表示イメージであり、各パラメータの実証結果ではありません。

もう一つ、今回の戦略で必ず比較対象に入れたいのが、**同じ平常時キャリーコストになるように調整した固定比率の先物ショート**です。

同一コストの固定ショートに対して、動的デルタ複製がどれだけ追加的な保護を提供できているかを確認すれば、プット複製を採用する付加価値も明確になります。これはIsraelov（2019）の株式保有比率引き下げとの比較や、Flint et al.の現金等価ヘッジとの比較にも通じる考え方です。([aqr.com](https://www.aqr.com/-/media/AQR/Documents/Journal-Articles/Pathetic-Protection-JAI-Wint19.pdf?utm_source=chatgpt.com), [researchgate.net](https://www.researchgate.net/publication/350696797_Managing_Tail_Risk_Part_I_Option-Based_Hedging?utm_source=chatgpt.com))

以上から、**運用戦略の選定には頑健性を考慮したTail-to-Carry Ratio、戦略の構造分析にはDownside Convexity／Carry**という使い分けが最も有用だと考えます。

---

**Sources:**

- [https://www.etf.com/docs/magazine/2/2014_243.pdf](https://www.etf.com/docs/magazine/2/2014_243.pdf?utm_source=chatgpt.com)
- [Carry, Convexity and Reliability – Navigating Tails Risk Hedging Dilemas](https://qfrg.wne.uw.edu.pl/seminars/65-carry-convexity-and-reliability-navigating-tails-risk-hedging/?utm_source=chatgpt.com)
- [Quantitative Investment Strategies: A New Paradigm for Risk Mitigation Portfolio Overlays.pdf](https://macrominds.org/wp-content/uploads/Macro_Minds_Conference_A_New_Paradigm_for_Risk_Mitigation_Portfolio_Overlays_20260529.pdf?utm_source=chatgpt.com#page=3)
- [Beyond Volatlity: Improving Risk Management Benchmark Performance](https://www.spglobal.com/spdji/en/documents/research/research-beyond-volatility-a-new-way-to-look-at-risk-managed-index-strategy-performance.pdf?utm_source=chatgpt.com)
- [Beyond Volatlity: Improving Risk Management Benchmark Performance](https://nexusrisk.com/documents/white-papers/Beyond%20Volatility%20-%20A%20New%20Way%20to%20Look%20at%20Risk%20Managed%20Index%20Strategy%20Performance.pdf?utm_source=chatgpt.com#page=28)
- [(PDF) Managing Tail Risk Part I: Option-Based Hedging](https://www.researchgate.net/publication/350696797_Managing_Tail_Risk_Part_I_Option-Based_Hedging?utm_source=chatgpt.com)
- [Microsoft Word](https://www.efmaefm.org/0efmameetings/efma%20annual%20meetings/2013-Reading/papers/EFMA2013_0350_fullpaper.pdf?utm_source=chatgpt.com#page=7)
- [A Theoretical Framework for Equity-Defensive Strategies](https://www.pimco.com/us/en/documents/ec069a01c89f024f95cb3ffd09df2e8abf2bf7833bd7590cfd5f00a55912b90e6a12db31fa6e35d1b9e0449f2c02e193?app=dot&utm_source=chatgpt.com#page=2)
- [Managed risk investment solutions: A case study on evaluating managed risk fund performance](https://media.milliman.com/v1/media/edge/images/millimaninc5660-milliman6442-prod27d5-0001/media/Milliman/PDFs/2025-Articles/7-15-25_Managed-risk-investment-solutions.pdf?utm_source=chatgpt.com#page=4)
- [volume 47
number 3
FEBRUARY 
2021
jpm.pm-research.](https://images.aqr.com/-/media/AQR/Documents/Journal-Articles/Portfolio-Protection-Its-a-Long-Term-Story.pdf?utm_source=chatgpt.com#page=7)
- [Tail Hedging](https://blog.thinknewfound.com/2020/06/tail-hedging/?utm_source=chatgpt.com)
- [1 

Quant Lab 
Put Replication: A Key Compone](https://www.investcorptages.com/wp-content/uploads/2025/12/Investcorp-Tages-Put-Replication-Note-2025-12-1.pdf?utm_source=chatgpt.com#page=2)
- [Drawdown: From Practice to Theory and Back Again](https://edoc.unibas.ch/entities/publication/dccfc907-d487-4f9a-a1a6-243192eb9d5b?utm_source=chatgpt.com)
- [An Introduction to Portfolio Insurance](https://fraser.stlouisfed.org/files/docs/publications/frbatlreview/pages/67082_1985-1989.pdf?utm_source=chatgpt.com#page=12)
- [https://www.aqr.com/-/media/AQR/Documents/Journal-Articles/Pathetic-Protection-JAI-Wint19.pdf](https://www.aqr.com/-/media/AQR/Documents/Journal-Articles/Pathetic-Protection-JAI-Wint19.pdf?utm_source=chatgpt.com)

- `Hedge_Efficiency.xlsx`



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)