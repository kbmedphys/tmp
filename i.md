# IVRVとセクターローテーション調査

**User:** Anonymous  
**Created:** 12/8/2026 23:08:16  
**Updated:** 12/9/2026 0:07:23  
**Exported:** 12/9/2026 7:33:31  
**Link:** [https://chatgpt.com/c/6b180f27-ec08-83e8-9afa-aab4270c7c37](https://chatgpt.com/c/6b180f27-ec08-83e8-9afa-aab4270c7c37)  

## Response:
2026/12/8 23:10:18 · gpt-6-pro

IVとRVの差が示す情報を、グリークス・ボラティリティサーフェイス・流動性に分けて調べ、米国11セクターETFの配分判断につながる形で整理します。特に、オプションの割高・割安を示す情報と、現物ETFの将来リターンを予測する情報を区別して検討します。

文献では、まず比較対象の揃え方が重要です。IVと過去RVの差には、保険料だけでなく、今後の変動率上昇予想も含まれます。また、ディーラーのガンマと流動性に関する実証は日中の値動きが中心なので、週次のセクター選択に使う場合は、予測期間の違いを踏まえた検証が必要です。

今回の問いに直接つながるCarr・Wuの研究では、実現ボラティリティも、オプションの行使価格・満期ごとのヘッジ損益に対応させて考えます。これを使うと、同じIV−RV差でも、ガンマ・ベガ・バンナ・ボルガの違いで意味が変わる理由を説明できます。

一方、オプション指標による株式リターン予測を再検証した近年の論文には、予測力の低下や価格観測時刻のずれを指摘するものもあります。こうした反証も含め、数式と検証仕様を備えた詳細レポートをファイル保存スキルで作成します。

米国セクターETF向けには、「相対リターンの予測」「保有中の下落リスク」「執行コスト」の3用途に分ける設計が適切だと考えます。公開OIだけではディーラーの売買方向を特定できないため、GEXは推計条件を明示して扱います。

データ仕様にも重要な点がありました。Cboeの日次商品のIV・Greeksは15:45時点で、OIは前夜の値です。また、一部の計算ではcall/putのIV差から借株料を逆算するため、文献の指標を再現するには、価格だけでなく計算方法の確認も必要です。

配分への落とし込みでは、IV−RVが大きいセクターでも、下方スキューの急化や流動性悪化が重なる場合はリスクを抑える設計にしています。逆に、オプション気配が乏しいだけなら、その情報の寄与を弱め、現物・業績の判断を残します。

詳細版には、11セクターそれぞれの確認項目、週次更新と実行ラグを含む検証手順、Cap-weight・Equal-weightとの比較方法までまとめています。数式と売買コストの扱いも点検しています。

> **プロジェクトファイルを検索する**
>
>
> **報告書の構成と文書形式を整理しています。**
>
> 報告書の構成と文書形式を整理しています。
>
> **調査項目と出典確認の準備を進めています。**
>
> 調査項目と出典確認の準備を進めています。
>
> **整理した報告書構成と調査項目・出典確認準備**
>
> 
>
> **プロジェクトファイルを検索した**
>
> 
>
> **Opening primary PDF sources**
>
> Opening primary PDF sources
>
> **開いた主要なPDF資料**
>
> 
>
> **19件のウェブサイトを検索しました**
>
> 
>
> **Building variance table**
>
> Building variance table
>
> **構築した分散表**
>
> 
>
> **Checking correlation inputs**
>
> Checking correlation inputs
>
> **相関分析の入力を確認した**
>
> 
>
> **Preparing to create files**
>
> Preparing to create files
>
> **ファイル作成の準備を整えた**
>
> 
>
> **15件のウェブサイトを検索しました**
>
> 
>
> **Aligning forecast horizons**
>
> Aligning forecast horizons
>
> **整合預測時間範圍**
>
> 
>
> **Awaiting OptionMetrics confirmation**
>
> Awaiting OptionMetrics confirmation
>
> **待機中**
>
> 
>
> **Defining horizon variance**
>
> Defining horizon variance
>
> **定義したホライズン分散**
>
> 
>
> **リスクプレミアム式を監査しています**
>
> リスクプレミアム式を監査しています
>
> **リスクプレミアム式を監査しました**
>
> 
>
> **17件のウェブサイトを検索しました**
>
> 
>
> **Creating detailed markdown skeleton**
>
> Creating detailed markdown skeleton
>
> **作成した詳細なMarkdown骨子**
>
> 
>
> **パッチを適用する**
>
>
> **Drafting the expansion patch**
>
> Drafting the expansion patch
>
> **拡張パッチを起草した**
>
> 
>
> **パッチを適用した**
>
> 
>
> **パッチを適用する**
>
>
> **Applying minor report patches**
>
> Applying minor report patches
>
> **Completing risk validation**
>
> Completing risk validation
>
> **適用済みレポート修正とリスク検証完了**
>
> 
>
> **レポート引用・参考文献整合性確認**
>
>
> **パッチ適用と文書統計計測および引用整合性確認を実施**
>
> 
>
> **パッチを適用する**
>
>
> **適用した**
>
> 
>
> **パッチを適用する**
>
>
> **パッチを適用した**
>
> 
>
> **Preparing metadata update**
>
> Preparing metadata update
>
> **準備したメタデータ更新**
>
> 
>
> **作成したIV-RVセクターローテーション調査レポート**
>
> 
>
> **パッチを適用する**
>
>
> **Defining q-p formulas**
>
> Defining q-p formulas
>
> **q-p公式を定義した**
>
> 
>
> **パッチを適用してレポートメタデータを保存・検証した**
>
> 
>
> 12m 42s考えました

## 結論

**IVとRVの差をセクターローテーションに活かすには、「分散リスクに対する補償」「現物の方向に関する情報」「ヘッジ取引が値動きを増幅・抑制する条件」を分けて読む必要があります。**

米国11セクターETFについては、次の順序で組み込むことを推奨します。

1. **IV・RVとサーフェイスから、将来の変動率・下方リスク・イベントリスクを予測する。**
2. **グリークスと流動性から、そのリスクが保有中に増幅しやすいか、どの程度の配分を執行できるかを評価する。**
3. **市場共通成分を除いたオプション情報が、既存の相対モメンタム・マクロ・業績判断にリターン予測力を追加するかを検証する。**

文献には、オプション由来の指標が将来の株式リターンを予測するという結果があります。ただし、対象が市場全体か個別株か、予測対象が現物収益かオプション収益か、期間が日中か四半期かによって意味が異なります。近年の再検証では、予測力の低下や価格観測時刻の不整合も指摘されています。したがって、**「IV-RVが大きいセクターを買う」という単独ルールより、リスク予測・配分量・執行と組み合わせる設計の方が、文献に即しています。** ([public.econ.duke.edu](https://public.econ.duke.edu/~boller/Published_Papers/rfs_09.pdf?utm_source=chatgpt.com), [papers.ssrn.com](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4766424&utm_source=chatgpt.com))

数式、実装仕様、検証手順、32項目の文献・公式資料を含む詳細版も作成しました。

[`iv_rv_sector_rotation_research_20261208.md`](sandbox:/workspace/scratch/14e71f8cd0fd/`iv_rv_sector_rotation_research_20261208.md`)

以下では主要な内容を説明します。調査日は2026年12月8日です。今回は文献調査と戦略設計であり、11ETFの実際のオプションチェーンによる計測・バックテストは行っていません。

---

## 1．IVとRVの差から、何が分かるのか

### 1.1　「過去RVとの差」と「予測RVとの差」を区別する

期間 $H$ の実現分散を $V^{real}_{t,t+H}$ として、

$$
q_t(H)=E_t^Q[V^{real}_{t,t+H}],
\qquad
p_t(H)=E_t^P[V^{real}_{t,t+H}]
$$

と置きます。

- $Q$：オプション価格に対応するリスク中立確率。
- $P$：現実の確率。
- $q_t$：オプション市場が価格付けする将来分散。
- $p_t$：統計モデル等で予測する将来分散。

本回答では、分散売り手側の補償が正になるよう、

$$
\boxed{VRP_t^{Q-P}(H)=q_t(H)-p_t(H)}
$$

と定義します。文献によって逆符号を使うため、比較時には定義の確認が必要です。モデルフリー分散と分散リスクプレミアムの基礎はCarr-Wu、条件付きの将来分散予測を使う重要性はDrechsler-Yaronが参考になります。([doi.org](https://doi.org/10.1093/RFS/HHN038?utm_source=chatgpt.com), [w4.stern.nyu.edu](https://w4.stern.nyu.edu/facdir/idrechsl/VolGotToDo.pdf?utm_source=chatgpt.com))

普段観測する「IVと過去RVの差」は、次のように分解できます。

$$
\underbrace{q_t(H)-V^{past}_{t-H,t}}_{\text{観測しやすい分散差}}
=
\underbrace{q_t(H)-p_t(H)}_{\text{分散リスクプレミアム}}
+
\underbrace{p_t(H)-V^{past}_{t-H,t}}_{\text{予想される分散の変化}}.
$$

**差が大きい理由は、保険料が高いからだけではありません。将来の変動が過去より大きくなると予想されている可能性もあります。**

例えば、説明用に次を考えます。

- 30日IV：25%
- 過去RV：20%
- 将来分散予測の平方根：28%

IV-過去RVは＋5 vol pointsですが、ATM分散を使った将来予測との差は、

$$
0.25^2-0.28^2=-0.0159
$$

です。この場合、「過去よりIVが高い」ことから、オプションが将来リスクに比べて割高とは判断できません。

### 1.2　単一のATM IV²は、厳密な期待分散ではない

ここにはもう一つ区別があります。

**ATMオプションから逆算したIVの二乗は、一般には $q_t(H)$ と一致しません。** スキューや裾の価格を含む分散を測るには、広いストライク範囲のオプション価格を使います。VIX型の計算もATMだけを使う方法ではありません。([cdn.cboe.com](https://cdn.cboe.com/resources/indices/governance/Cboe_Volatility_Index_Mathematics_Methodology.pdf?utm_source=chatgpt.com#page=3))

11セクターETFでは、実装を次の二段階にすると扱いやすいです。

| 段階 | 指標 | 位置付け |
|---|---|---|
| 初期版 | 30日ATM IV² - 同期間の予測分散 | ATMベースの分散差代理指標 |
| 拡張版 | モデルフリー・インプライド分散 - 予測分散 | スキュー・翼の価格も含む指標 |

拡張版でも、遠いストライクの気配欠落、補間、Americanオプションの補正などによる誤差は残ります。

### 1.3　現物ETFの方向が一意に決まらない理由

大きなIV-RV差には、少なくとも次が混在します。

| 要因 | 示唆 |
|---|---|
| リスク回避・保険需要の増加 | リスクを負担する対価が大きくなる可能性 |
| 将来の変動・ジャンプ予想 | 今後の損失分布が広がる可能性 |
| 下方情報を持つ投資家の取引 | 将来の現物下落に関する情報の可能性 |
| 仲介者の在庫・ヘッジ制約 | オプション供給コスト上昇の可能性 |
| 気配の陳腐化・spread拡大 | 観測IVの信頼度低下 |

不完全ヘッジ下では、顧客需要と仲介者のリスク負担がオプション価格に影響することが、Gârleanu-Pedersen-Poteshmanの需要型価格付けで示されています。([aqr.com](https://www.aqr.com/Insights/Research/Journal-Article/DemandBased-Option-Pricing?utm_source=chatgpt.com))

したがって、**高いIV-RV差が「高い期待補償」を示す場合と、「悪化するリスク」を示す場合を、サーフェイス・価格動向・流動性で判別する**ことが戦略上の課題になります。

---

## 2．1次・2次グリークスから見たIV・RV

### 2.1　それぞれ何を測るのか

オプション価格を $C(S,\sigma,t,r)$ とします。ここで $t$ は経過する時間、$\sigma$ は小数表示のIVです。

| 分類 | Greek | 定義 | IV・RVとの関係 |
|---|---|---|---|
| 1次 | Delta | $C_S$ | 現物価格への方向性の感応度 |
| 1次 | Theta | $C_t$ | 時間経過による価値変化 |
| 1次 | Vega | $C_\sigma$ | IV再評価による損益 |
| 1次 | Rho | $C_r$ | オプション価格の金利感応度 |
| 2次 | Gamma | $C_{SS}$ | 現物変動を損益へ変換する重み、デルタ変化 |
| 2次 | Vanna | $C_{S\sigma}$ | 価格とIVの同時変化、IV変化によるデルタ変化 |
| 2次 | Volga／Vomma | $C_{\sigma\sigma}$ | IV変化の非線形効果 |
| 2次 | Charm | $C_{St}$ | 時間経過によるデルタ変化 |

Gammaは数学的には2次Greekです。Charmは残存期間に対する微分として定義される場合もあり、その場合は上記と符号が逆になります。Vega・Vannaも「IV 1.00当たり」と「1 vol point当たり」を統一する必要があります。([optionseducation.org](https://www.optionseducation.org/news/may-office-hours-faqs?utm_source=chatgpt.com))

なお、現物ETFだけを保有する場合、ETF価格に対するガンマ・ベガはゼロです。ここで読むのは、**周辺のオプション市場にある感応度が、価格付けやヘッジ売買を通じて現物へ及ぼす影響**です。

### 2.2　IV-RVは、ガンマ・シータを通じてオプション損益になる

連続価格、一定の価格付けIV、連続デルタヘッジという基本設定で、金利・配当を調整すると、ロングオプションの局所的な損益は、

$$
\boxed{
d\Pi
\simeq
\frac12\Gamma S^2
\left(
\sigma_{real,inst}^2-\sigma_{imp}^2
\right)dt
}
$$

と表せます。

この式から分かることは、次の二点です。

- 実現変動から得る収益と、オプション価格に織り込まれた時間価値が対になる。
- 同じ実現分散でも、**どの価格帯・どの時点で変動したか**により、ガンマを通じた損益が異なる。

したがって、満期までのヘッジ損益は、通常の等ウェイトRVと開始時IVの差だけでは決まりません。個別オプションでは、経路上のドルガンマで重み付けされた分散が重要です。分散スワップと個別オプションを区別する理由でもあります。([emanuelderman.com](https://emanuelderman.com/more-than-you-ever-wanted-to-know-about-volatility-swaps-the-journal-of-der/?utm_source=chatgpt.com))

この点に直接対応するのが、**Carr-Wu（2016）のORV・OEV**です。

- **ORV**：そのオプションをデルタヘッジした事後損益がゼロになるボラティリティ。
- **OEV**：そのオプションの期待ヘッジ損益がゼロになる事前ボラティリティ。

同じ現物経路でも行使価格・満期が違えばORVは異なり得ます。つまり、IVにサーフェイスがあるのと同様に、比較対象の実現・期待ボラティリティも契約ごとに考える枠組みです。([engineering.nyu.edu](https://engineering.nyu.edu/sites/default/files/2018-09/CarrJournalofFinEconomics2016.pdf?utm_source=chatgpt.com#page=1))

### 2.3　IVが動くと、ベガ・バンナ・ボルガも重要になる

金利・キャリーを別途扱う2次展開では、

$$
\begin{aligned}
dC \simeq {}&
\Delta\,dS+\Theta\,dt+\nu\,d\sigma\\
&+\frac12\Gamma(dS)^2
+\mathrm{Vanna}\,dS\,d\sigma
+\frac12\mathrm{Volga}(d\sigma)^2.
\end{aligned}
$$

ここで $\nu$ はVegaです。

このため、例えば「IVが過去RVより高いから売った」という取引でも、その後IVが急上昇すれば、ベガ損失が生じます。価格下落とIV上昇が同時に起こればVannaが、IV変化が大きければVolgaが効きます。**Volgaも、すべてのmoneynessで常に正というわけではありません。**

また、実際のサーフェイスではATM水準、左側の翼、右側の翼、満期方向が別々に動きます。したがって実務では、単一のVegaだけでなく、満期・Δ帯別、またはサーフェイス因子別の感応度を見る必要があります。

セクターローテーションへの応用では、おおむね次の役割分担が合理的です。

| 満期帯 | 主な用途 |
|---|---|
| 0～7日 | 直近の経路リスク、満期、執行タイミング |
| 14～30日 | 約2週間保有に近い変動・イベントリスク |
| 60～90日 | 不確実性の持続性、中期のリスク再評価 |

これは提案上の使い分けです。短期ATMはGamma、長期はVegaの比重が高まりやすいものの、moneyness・IV・契約量を揃えずに単純比較はできません。

---

## 3．ボラティリティサーフェイスから追加で読む情報

### 3.1　水準・スキュー・曲率・期間構造を分ける

フォワード $F$、対数moneyness $k=\log(K/F)$、残存期間 $\tau$ を用いて、

$$
\sigma_{imp}(k,\tau),
\qquad
w(k,\tau)=\tau\sigma_{imp}^2(k,\tau)
$$

を考えます。

11セクター共通で、最初に追う特徴量は以下です。

| 特徴量 | 定義例 | 読み方 |
|---|---|---|
| ATM水準 | 14・30・90日IV | 不確実性の大きさ |
| 分散差 | $q_{30}-\widehat p_{30}$ | リスク補償の代理 |
| Downside skew | $IV_{25\Delta P}-IV_{25\Delta C}$ | 下方保険の相対的な高さ |
| Put wing premium | $IV_{25\Delta P}-IV_{ATM}$ | 左側のリスク再評価 |
| Butterfly | $(IV_{25\Delta P}+IV_{25\Delta C})/2-IV_{ATM}$ | 翼・尾部・vol-of-vol等の複合情報 |
| 期間構造 | 30日と90日、前方分散 | 直近イベントと持続的な不確実性の区別 |
| 週間変化 | IV・skewの5日変化 | リスク評価の変化 |
| 価格連動残差 | 通常の株価反応を除いたIV変化 | 価格だけでは説明しにくい再評価 |

ここでのDownside skewは「put-call」です。一般的な「call-put」のrisk reversalとは符号が逆になります。

さらに、**同じストライク・同じ満期のcall IV-put IV**とも異なります。後者はput-call parityからの乖離を測る指標で、配当・借株・早期行使などの影響を受けます。

また、次の微分はそれぞれ別物です。

- スキュー：IVのストライク方向の傾き。
- Gamma：オプション価格の現物価格方向の2階微分。
- サーフェイスの曲率：IVのストライク方向の曲率。
- Volga：オプション価格のIV方向の2階微分。

### 3.2　期間構造は「総分散」で見る

同じ定義の満期別インプライド分散 $q(\tau)$ があれば、前方分散は、

$$
fvar(\tau_1,\tau_2)
=
\frac{\tau_2q(\tau_2)-\tau_1q(\tau_1)}
{\tau_2-\tau_1}
$$

で表せます。

**短期IVが長期IVを上回っていても、それだけで異常価格ではありません。** 例えば直近に大きなイベントがあると、同じイベント分散が短期の年率IVを強く押し上げます。

これを概念的に、

$$
w(\tau)
\simeq
v_{base}\tau
+
e\,
1_{\{\text{満期までにイベントがある}\}}
$$

と置けば理解できます。

したがって、

- 短期だけ高い：直近イベントの寄与が大きい可能性。
- 中長期まで高い：不確実性の持続が価格付けされている可能性。
- イベント後に短期IVが低下：予定イベント分散が消えただけの可能性。

となります。

Vasquezの研究では期間構造と将来のストラドル収益の関係が示されていますが、これは**オプション収益**についての結果です。「順ザヤのセクターほど現物ETFが上昇する」という証拠ではありません。([cambridge.org](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/equity-volatility-term-structures-and-the-cross-section-of-option-returns/F0A40E99FD2458367DD9A56A89783D38?utm_source=chatgpt.com))

### 3.3　同じ静的サーフェイスでも、動き方によってヘッジ量が変わる

負のスキューがある場合、スポット上昇で新たなATMが高いストライクへ移ると、固定ストライクのIVが不変でもATM IVは下がり得ます。Dermanのsticky-strike／sticky-deltaの整理は、この違いを扱う実務的な出発点です。([emanuelderman.com](https://emanuelderman.com/wp-content/uploads/1999/03/risk-regimes_of_volatility.pdf?utm_source=chatgpt.com#page=23))

あるシナリオでIVを $\sigma=\sigma(S,K,T)$ とすれば、連鎖律から、

$$
\Delta_{eff}
=
\Delta_{BS}+\nu\sigma_S,
$$

$$
\boxed{
\Gamma_{eff}
=
\Gamma_{BS}
+2\,\mathrm{Vanna}\,\sigma_S
+\mathrm{Volga}\,\sigma_S^2
+\nu\sigma_{SS}
}
$$

となります。

これは、**固定IVで計算したGammaと、サーフェイスの変動を含めた実効的な感応度は異なる**という意味です。実際のディーラーがこの規則でヘッジしていると観測したものではありません。

実務では、固定満期・固定Δの指標を作ると同時に、

$$
\Delta IV_t=\alpha+\beta r_{ETF,t}+\varepsilon_t
$$

のような過去推計を使い、通常のspot-vol連動と、それを超える変化を分ける方法が考えられます。

### 3.4　セクターETFでは「相関」も含まれる

構成銘柄ウェイトを $a_i$ とすると、短期間の分散は概ね、

$$
\sigma_{ETF}^2
\simeq
\sum_i a_i^2\sigma_i^2
+
2\sum_{i<j}a_ia_j\sigma_i\sigma_j\rho_{ij}
$$

です。

そのため、ETFのIV上昇には、個別銘柄の変動予想だけでなく、**構成銘柄が同時に動くリスクの上昇**も含まれます。個別株IVの単純加重平均とETFのIVを直接比較してはいけません。

相関リスクの価格付けはDriessen-Maenhout-Vilkovが分析しています。同研究は、売買摩擦がその収益化を制約することも示しています。セクター運用では、相関情報をまず分散効果・同時下落リスクの診断へ使うのが適切です。([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/10.1111/j.1540-6261.2009.01467.x?utm_source=chatgpt.com))

---

## 4．流動性を加えると、何が変わるか

### 4.1　流動性は三つの市場で測る

| 市場 | 測る指標 | 戦略への用途 |
|---|---|---|
| オプション | bid-ask、気配更新、サイズ、有効ストライク・満期の被覆 | IV・skewの信頼度 |
| ETF現物 | spread、板深度、ドルADV、価格impact | 配分変更の執行可能性 |
| 構成銘柄・設定解約 | バスケットの流動性、集中度、NAV乖離 | ストレス時の潜在流動性 |

ETFには流通市場と設定・解約市場があるため、ETF自身の出来高だけでは流動性は決まりません。加えて、仲介者の資金調達制約と市場流動性は、相互に悪化し得ます。([ssga.com](https://www.ssga.com/us/en/individual/resources/education/understanding-the-etf-liquidity-ecosystem?utm_source=chatgpt.com), [markus.scholar.princeton.edu](https://markus.scholar.princeton.edu/publications/market-liquidity-and-funding-liquidity?utm_source=chatgpt.com))

**出来高が多いこと、OIが多いこと、流動性が高いことは同義ではありません。** 急変時に出来高が増えていても、spread拡大・depth低下により執行は難しくなり得ます。

### 4.2　オプションspreadは、シグナルの測定誤差になる

VegaがIV 1.00当たりの値なら、気配の半幅に対応するIV幅は局所的に、

$$
\mathrm{IV\ halfwidth}
\simeq
\frac{Ask-Bid}{2\,Vega}
$$

です。

IV-予測RVの差が、この幅やRV予測誤差と同程度であれば、割高・割安の判断には強い確信を持てません。実装では、midのIVだけでなく、bid・askから計算した範囲も保存することを勧めます。

ここで、現物ETFを売買する戦略では、

- オプションspread：主に**情報の信頼度**。
- ETF現物のspread・impact：**実際の売買コスト**。

として扱います。オプションを取引しない戦略に、オプションspreadをそのまま執行費用として課すのは不適切です。

### 4.3　グリークスを「ヘッジ需要」に変換する

ディーラーの符号付きネット契約数を $n_j$、契約乗数を $m_j$ とすると、デルタ中立に必要な現物口数は、

$$
H=-\sum_j n_jm_j\Delta_j
$$

です。

したがって、ポジション量を固定した局所近似では、

$$
dH
\simeq
-\sum_j n_jm_j
\left(
\Gamma_jdS
+\mathrm{Vanna}_jd\sigma_j
+\mathrm{Charm}_jdt
\right).
$$

これに新規取引・解消による在庫変化が加わります。

| ディーラーの状態 | 上昇時 | 下落時 | 価格への条件付き影響 |
|---|---|---|---|
| Gamma正 | ヘッジ売り | ヘッジ買い | 変動を抑える可能性 |
| Gamma負 | ヘッジ買い | ヘッジ売り | 変動を増幅する可能性 |

**Gamma負は、下落予測そのものではありません。上昇局面では上昇を増幅する可能性もあります。**

Barbon-Buraschiの「Gamma Fragility」は、Gammaと非流動性の交互作用を、日中のモメンタム・反転・変動と関連付けています。ただし、これは約2週間先のセクター順位を直接検証したものではありません。([abarbon.com](https://www.abarbon.com/assets/Barbon_Buraschi_2021_Gamma_Fragility.pdf?utm_source=chatgpt.com#page=1))

### 4.4　GEXは符号の推計と単位が重要

現物が1%上昇したときの、オプション・デルタ増分のドル価値を、

$$
GEX^D_{\$,1\%}
=
0.01S^2\sum_jn_jm_j\Gamma_j
$$

と定義できます。必要な現物ヘッジ売買は、一次近似でその逆符号です。

ただし、**公開OIだけでは $n_j$ の符号は分かりません。** OIには必ず買い手と売り手が対応するため、callに正、putに負を機械的に付ける方法は、ディーラー在庫の観測値ではありません。([optionseducation.org](https://www.optionseducation.org/referencelibrary/faq/general-information?utm_source=chatgpt.com))

CboeのSPX 0DTE分析も、参加者別・売買別・新規決済別の情報からnet positionを計測しており、大きなgross volumeが大きなnet gammaを意味するとは限らないことを示しています。([cboe.com](https://www.cboe.com/insights/posts/volatility-insights-evaluating-the-market-impact-of-spx-0-dte-options/?utm_source=chatgpt.com))

流動性との組合せには、例えば、

$$
Fragility
=
\frac{\max(-\widehat{GEX}^D_{\$,1\%},0)}
{\mathrm{Dollar\ ADV}}
$$

を候補にできます。ただしこれは提案上の粗い尺度です。ADVは瞬間の板深度ではなく、ディーラーが指数先物や構成銘柄でヘッジする可能性もあります。

したがって、既存のGEXダッシュボードへ追加するなら、**Net GEXの数字だけでなく、推計方法・符号の確信度・現物depth・短期満期への集中**を併記することを勧めます。

---

## 5．文献で確かめられたことと、その限界

主要な実証を、予測対象別に整理すると以下のようになります。

| 文献 | 確認された関係 | 今回への含意 |
|---|---|---|
| **Bollerslev, Tauchen & Zhou（2009）** | 市場全体の分散差代理が高いと将来リターンが高い。特に四半期先で強い | 市場リスク予算の参考。週次セクター順位とは区別する。([public.econ.duke.edu](https://public.econ.duke.edu/~boller/Published_Papers/rfs_09.pdf?utm_source=chatgpt.com)) |
| **Bali & Hovakimian（2009）** | 個別株のRV-IVと将来現物リターンが負の関係 | IV-RVへ符号を反転すると正。ただしvolatility spreadであり、厳密な分散VRPではない。([pubsonline.informs.org](https://pubsonline.informs.org/doi/10.1287/mnsc.1090.1063?utm_source=chatgpt.com)) |
| **Cremers & Weinbaum（2010）** | 同一K・満期でcallが相対的に高い株ほど将来リターンが高い。オプション高流動性・現物低流動性で強い | 情報がどちらの市場に現れるかが重要。ETFへ効果の大きさをそのまま移せない。([cambridge.org](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/deviations-from-putcall-parity-and-stock-return-predictability/D9BA8F97580328AAFD7988B092FE5D50?utm_source=chatgpt.com)) |
| **Xing, Zhang & Zhao（2010）** | OTM put-ATM callのsmirkが急な個別株ほど、将来リターンが低い | 下方情報の候補。ただし体系的な保険需要とも区別が必要。([eng.pbcsf.tsinghua.edu.cn](https://eng.pbcsf.tsinghua.edu.cn/__local/A/24/EA/815CC33800CAA0F7D894E9292A1_6CC8B38B_27B25.pdf?e=.pdf&utm_source=chatgpt.com)) |
| **An, Ang, Bali & Cakici（2014）** | call IVの上昇とput IVの上昇では、将来現物リターンとの関係が異なる | 「IV上昇」を一つにまとめると方向情報を失う。([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/10.1111/jofi.12181?utm_source=chatgpt.com)) |
| **Honarvar & Howard（2024 WP／2025掲載）** | 古典的オプション指標の予測力が2008年以降低下。非同期価格を補正すると以前の成績も低下 | 最近の実行可能なデータでの再検証が必須。([papers.ssrn.com](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4766424&utm_source=chatgpt.com), [clinthoward.github.io](https://clinthoward.github.io/research/?utm_source=chatgpt.com)) |

特に最後の研究は重要です。古い文献のリターン差を、現在の期待アルファとしてそのまま使うことはできません。

今回確認した資料の範囲では、**「IV-RV＋サーフェイス＋流動性」の組合せが、米国11セクターETFの2週間保有で安定して超過収益を生むことを直接示す証拠は確認できませんでした。** 以下の戦略は、その検証に向けた設計です。

---

## 6．米国11セクターETFへの具体的な実装案

### 6.1　方向予測とリスク予測を分離する

週次更新・約2週間保有なら、次の三つを別に予測します。

**① 相対リターン**

$$
y^{return}_{s,t}
=
R^{TR}_{s,t+\ell:t+\ell+H}
-
R^{TR}_{B,t+\ell:t+\ell+H}.
$$

$s$ はセクター、$B$ はベンチマーク、$\ell$ は実行ラグです。

**② 保有中のリスク**

将来実現分散、下方半分散、最大逆行幅、ポートフォリオのストレス損失を評価します。

**③ 執行コスト**

ETFのspread・impact・注文参加率を予測します。

この分離により、例えば「リターン予測には寄与しないが、下落局面の保有量を適切に減らす指標」を、役に立たないと誤判定することを避けられます。

### 6.2　P側の将来分散を先に作る

高頻度データがあれば、日次・週次・月次の実現分散を使うHAR型を基準にします。CorsiのHAR-RVは、異なる時間スケールの持続性を簡潔に扱う方法です。([doi.org](https://doi.org/10.1093/jjfinec/nbp001?utm_source=chatgpt.com))

実装候補は、

$$
\log\widehat p_{s,t}(H)
=
a_s
+b_d\log RV^{var}_{1}
+b_w\log RV^{var}_{5}
+b_m\log RV^{var}_{22}
+c\log IV_{30}^2
+d^\top Event_{s,t}
$$

です。

これは提案仕様です。直接H日予測にするか日次予測を集計するか、夜間・ジャンプ・対数逆変換をどう扱うかを固定し、過去データだけで推定します。

日次価格しかない初期段階なら、EWMA等を基準にして構いません。ただし、高頻度の実現分散を用いた研究と同等の測定精度とは扱いません。

### 6.3　市場共通の情報を除く

全セクターでIVが上昇しているだけでは、セクターの順位情報が弱い場合があります。

そこで、

$$
VRP^\perp_{s,t}
=
VRP_{s,t}
-\widehat a_{s,t}
-\widehat b_{s,t}VRP_{market,t}
$$

のような過去推計の残差を候補にします。これは統計的な市場残差であり、厳密な構造上の固有リスクプレミアムとは区別します。

また、生の分散差は元来高ボラのセクターを上位にしやすいため、各セクター自身の過去分布で標準化することが重要です。

初期モデルは、次の6特徴程度に絞ります。

1. 30日分散差の市場残差。
2. 30日downside skewの過去比。
3. skewの週間変化。
4. 30／90日期間構造。
5. 現物の相対モメンタム。
6. 現物流動性の変化。

GEX×非流動性、構成銘柄のイベント分散、相関などは、追加価値を確認してから加えます。

### 6.4　オプション情報の品質で、追加判断を縮小する

例えば、

$$
\widehat\alpha_{s,t}
=
\widehat\alpha^{base}_{s,t}
+
c_{s,t}\widehat\alpha^{option}_{s,t},
\qquad 0\le c_{s,t}\le1
$$

とします。

$c$ は気配幅、更新頻度、ストライク被覆、補間量、予測誤差による品質です。

ここで重要なのは、

- オプション気配が悪い → オプション由来の追加判断を弱める。
- 現物spread・depthが悪化 → 執行量・リスク上限を制約する。

を分けることです。オプション情報が欠測になったからといって、経済的な流動性悪化の警報まで消してはいけません。

### 6.5　条件付きのOW／UW判断

以下は実測値による評価ではなく、研究仮説としての判断表です。

| 状態 | 解釈候補 | 対応案 |
|---|---|---|
| 分散差が大きい、skew安定、将来RV予測安定、相対トレンド良好 | リスク補償が厚い可能性 | 基礎シグナルを確認して小幅OW |
| 分散差が大きい、skew急化、短期IV突出、depth低下 | 下方情報・保険需要・供給制約が重なる可能性 | 上限縮小、UW、執行分割 |
| 分散差が小さい／負、業績・価格は良好 | 実現変動が増える可能性 | 方向と配分量を分け、自動的に売らない |
| イベント後にIV低下、skew正常化、流動性回復 | イベント消滅・ストレス解消 | リスク制約を段階的に緩和 |
| オプション気配が疎、現物情報は良好 | オプションの測定誤差が大きい | 追加判断を縮小し、基礎戦略を維持 |

**同じIV-RV差でも、スキュー・イベント・流動性が違えば、適切な配分は異なる**という設計です。

### 6.6　配分へ変換する

ベンチマークを $b$、アクティブ配分を $a$、最終配分を $w=b+a$ として、

$$
\max_a
\left\{
a^\top\widehat\alpha
-\frac{\lambda}{2}a^\top\widehat\Sigma a
-\eta\sum_s\widehat c_s
\left|b_s+a_s-w^{pre}_s\right|
\right\}
$$

を基本形にできます。

ここに、

- $\sum_s a_s=0$、$w_s\ge0$。
- 各セクターのアクティブ幅。
- Tracking Error上限。
- ポートフォリオのストレス損失上限。
- 売買回転率・参加率制限。

を加えます。

例えば、株式スリーブ内のアクティブ幅を±2 percentage pointsとするのは初期検証の一案です。これは推奨最適値ではなく、事前固定して検証すべき設計パラメータです。

60/40へ接続する場合は、各セクターの配分を株式60%に掛けます。株式スリーブ内±2ポイントは総ポートフォリオでは±1.2ポイントです。IEFの配分変更は、別途金利リスクの判断として扱います。

---

## 7．11セクターで追加すべき確認項目

対象はState Streetの公式11セクターETFです。以下は各セクターの事業リスクを分析変数へ落とした提案であり、現時点の投資判断ではありません。([ssga.com](https://www.ssga.com/us/en/intermediary/capabilities/equities/sector-investing/select-sector-etfs?utm_source=chatgpt.com), [sec.gov](https://www.sec.gov/Archives/edgar/data/1064641/000119312526027312/d15107d485bpos.htm?utm_source=chatgpt.com))

| ETF | セクター | サーフェイスと併せる確認項目 |
|---|---|---|
| **XLK** | 情報技術 | 主要構成銘柄の決算集中、実質金利、成長期待 |
| **XLC** | コミュニケーション | 主要決算、広告・通信の違い、規制、集中度 |
| **XLY** | 一般消費財 | 消費・雇用、金利、主要銘柄の固有イベント |
| **XLP** | 生活必需品 | 投入コスト、価格転嫁、消費量 |
| **XLE** | エネルギー | 原油・ガス、供給／需要ショック、地政学 |
| **XLF** | 金融 | 金利曲線、信用・調達環境、規制 |
| **XLV** | ヘルスケア | 医療政策、承認・訴訟、決算 |
| **XLI** | 資本財 | 設備投資、受注、景気・貿易 |
| **XLB** | 素材 | 資源価格、ドル、世界需要 |
| **XLU** | 公益 | 金利・調達費、規制料金、設備投資 |
| **XLRE** | 不動産 | 金利・信用、借換え、物件用途・賃料 |

例えばXLEでは、価格上昇とIV上昇の組合せが、供給不安による上方リスクを含む場合があります。全セクターに「IV上昇＝弱気」を固定適用しないことが重要です。

また、XLU・XLREは直近RVが低くても、金利イベントを含めた将来分散予測では評価が変わり得ます。大型構成銘柄の集中度が重要なETFでは、その時点のウェイトと決算日を使います。

---

## 8．実装で結果を大きく変えるデータ上の論点

### 8.1　同じ日付でも、同じ情報時点とは限らない

CboeのOption EOD Summaryでは、15:45 ETと引けの気配が収録されますが、追加計算されるIV・Greeksは15:45時点です。したがって、15:45のIV・Gammaと16:00の現物価格を無自覚に混ぜると、moneynessやGEXが不整合になります。([datashop.cboe.com](https://datashop.cboe.com/option-eod-summary?utm_source=chatgpt.com))

また、同社のOIは前夜のOCC値を当日の開始時から使用し、日中は固定、翌朝更新という仕様です。日付だけでなく、観測時刻・公表時刻・到着時刻を管理する必要があります。([datashop.cboe.com](https://datashop.cboe.com/faqs?utm_source=chatgpt.com))

### 8.2　ETFオプションのAmerican性

ETFオプションはAmerican型で、標準契約は100口ですが、企業行動で調整契約も生じます。European型SPX向けの式を、生のETFオプション価格へそのまま適用しない設計が必要です。([theocc.com](https://www.theocc.com/clearance-and-settlement/clearing/etf-options?utm_source=chatgpt.com))

特に、配当・早期行使・借株・低Vegaの影響を処理します。価格付けには当時の実価格を使い、投資リターン用の配当調整価格と区別します。

### 8.3　ベンダーの計算方法がシグナルを変える

実務上かなり重要なのが、**同一K・満期のcall-put IV差**です。

CboeのFAQには、callとputのIV差を小さくするように借株料を逆算する方法が記載されています。このような算出済みIVを用いると、文献で予測変数として使われた差が、計算方法によって圧縮され得ます。([datashop.cboe.com](https://datashop.cboe.com/faqs?utm_source=chatgpt.com))

したがって、LSEG・OptionMetrics・Cboe等のいずれを使う場合も、「IVというフィールドがある」だけでは不十分です。原気配、キャリー仮定、時刻、補間方法を確認します。

OptionMetrics IvyDB ETFは、気配・OI・Greeks・企業行動・標準化サーフェイスを提供しますが、補間値があることと、その点に実際の厚い市場が存在したことは区別すべきです。([optionmetrics.com](https://optionmetrics.com/etfs/?utm_source=chatgpt.com))

### 8.4　共通バックテスト期間

XLCの設定日は2018年6月18日です。11ETFをそのまま取引する検証を、それ以前へ遡らせることはできません。さらに、オプションの実際の被覆と学習期間を確保した後から評価する必要があります。([ssga.com](https://www.ssga.com/us/en/intermediary/etfs/state-street-communication-services-select-sector-spdr-etf-xlc?utm_source=chatgpt.com))

---

## 9．検証の進め方と導入優先順位

### 比較は段階的に行う

| 比較 | 確認する追加価値 |
|---|---|
| Cap-weight／Equal-weight | 基準となる収益・リスク |
| 既存の相対モメンタム・マクロ戦略 | ベース戦略 |
| ＋IV／予測RV差 | 分散差の追加価値 |
| ＋skew・期間構造 | サーフェイスの追加価値 |
| ＋流動性・測定品質 | 誤信号・コストの改善 |
| ＋条件付きGEX | 保有中損失・執行の改善 |

Cap-weightは、その時点のセクター時価総額等から定義し、ETFのAUM比率は使いません。

実行仕様は、金曜日までの利用可能データでシグナルを固定し、1営業日・2営業日ラグを比較する形が適しています。約2週間保有を毎週開始するなら資金を分けて保有を重ねますが、厳密な10営業日と「2回の週次期間」は祝日で一致しないため、どちらかを明示します。

片道10bpsを基準にするなら、

$$
TC_t
=
0.001\sum_s
\left|
w^{post}_{s,t}-w^{pre,drift}_{s,t}
\right|
$$

です。複数の保有部分が同一口座で反対売買する場合、内部相殺後の実取引に課金します。

評価では、収益だけでなく次を分けます。

- **方向予測**：Rank IC、コスト後active return、IR。
- **リスク予測**：将来RVの予測誤差、下方損失、最大逆行幅。
- **運用成績**：TE、最大DD、ES、回転率、執行費用。

11ETF間の相関と保有期間の重複があるため、11×観測週数を独立標本数として扱わないことも重要です。標準化・市場残差化・特徴選択まで含めて、過去データのみで更新します。

**導入の第一段階では、30日IV／予測RV差、25Δスキュー、30／90日期間構造、現物流動性を揃え、既存配分のリスク上限に使うことを勧めます。** そのうえで、相対リターンへの追加予測力が残る指標だけをOW／UWの方向判断へ加えます。GEX・Vanna・Charmは、在庫推計の確信度を示しながら、まず保有中の経路リスクと執行へ使うのが適切です。

---

**Sources:**

- [hhp008_LR](https://public.econ.duke.edu/~boller/Published_Papers/rfs_09.pdf?utm_source=chatgpt.com)
- [Better Opt Out: Revisiting the Predictive Power of Options-implied Signals](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4766424&utm_source=chatgpt.com)
- [Variance Risk Premiums](https://doi.org/10.1093/RFS/HHN038?utm_source=chatgpt.com)
- [https://w4.stern.nyu.edu/facdir/idrechsl/VolGotToDo.pdf](https://w4.stern.nyu.edu/facdir/idrechsl/VolGotToDo.pdf?utm_source=chatgpt.com)
- [Cboe_1-Day_Volatility_Index_Methodology](https://cdn.cboe.com/resources/indices/governance/Cboe_Volatility_Index_Mathematics_Methodology.pdf?utm_source=chatgpt.com#page=3)
- [Demand-Based Option Pricing](https://www.aqr.com/Insights/Research/Journal-Article/DemandBased-Option-Pricing?utm_source=chatgpt.com)
- [May Office Hours FAQs: Implied Volatility, Greek Exposure, and Market Maker Activity](https://www.optionseducation.org/news/may-office-hours-faqs?utm_source=chatgpt.com)
- [More Than You Ever Wanted to Know About Volatility Swaps (The Journal of Derivatives)](https://emanuelderman.com/more-than-you-ever-wanted-to-know-about-volatility-swaps-the-journal-of-der/?utm_source=chatgpt.com)
- [Analyzing volatility risk and risk premium in option contracts: A new theory](https://engineering.nyu.edu/sites/default/files/2018-09/CarrJournalofFinEconomics2016.pdf?utm_source=chatgpt.com#page=1)
- [Equity Volatility Term Structures and the Cross Section of Option Returns | Journal of Financial and Quantitative Analysis](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/equity-volatility-term-structures-and-the-cross-section-of-option-returns/F0A40E99FD2458367DD9A56A89783D38?utm_source=chatgpt.com)
- [The Price of Correlation Risk: Evidence from Equity Options](https://onlinelibrary.wiley.com/doi/10.1111/j.1540-6261.2009.01467.x?utm_source=chatgpt.com)
- [ETF liquidity explained: Where it comes from and why it matters](https://www.ssga.com/us/en/individual/resources/education/understanding-the-etf-liquidity-ecosystem?utm_source=chatgpt.com)
- [Market Liquidity and Funding Liquidity](https://markus.scholar.princeton.edu/publications/market-liquidity-and-funding-liquidity?utm_source=chatgpt.com)
- [Gamma Fragility](https://www.abarbon.com/assets/Barbon_Buraschi_2021_Gamma_Fragility.pdf?utm_source=chatgpt.com#page=1)
- [www.cboe.com](https://www.cboe.com/insights/posts/volatility-insights-evaluating-the-market-impact-of-spx-0-dte-options/?utm_source=chatgpt.com)
- [Volatility Spreads and Expected Stock Returns](https://pubsonline.informs.org/doi/10.1287/mnsc.1090.1063?utm_source=chatgpt.com)
- [What Does the Individual Option Volatility Smirk Tell Us About Future Equity Returns?](https://eng.pbcsf.tsinghua.edu.cn/__local/A/24/EA/815CC33800CAA0F7D894E9292A1_6CC8B38B_27B25.pdf?e=.pdf&utm_source=chatgpt.com)
- [Research](https://clinthoward.github.io/research/?utm_source=chatgpt.com)
- [SELECT SECTOR SPDR TRUST](https://www.sec.gov/Archives/edgar/data/1064641/000119312526027312/d15107d485bpos.htm?utm_source=chatgpt.com)
- [Option EOD Summary](https://datashop.cboe.com/option-eod-summary?utm_source=chatgpt.com)
- [OCC](https://www.theocc.com/clearance-and-settlement/clearing/etf-options?utm_source=chatgpt.com)
- [IvyDB ETF | Historical Options Data on US Listed ETFs](https://optionmetrics.com/etfs/?utm_source=chatgpt.com)

## Response:
2026/12/8 23:35:48 · gpt-6-pro

あります。前回のIV−RV中心の整理を広げ、グリークスやサーフェイスの情報を売買・配分ルールに使った研究を確認します。現物の方向予測に使う戦略と、オプション自体を取引する戦略を分け、米国11セクターETFに応用できる範囲も整理します。

米国9セクターETFについて、オプション・サーフェイスから配分を決め、取引コスト控除後の成績まで検証した論文が見つかりました。グリークスを直接使う例もあり、ガンマに基づく現物株の選択や、デルタ・ベガを中立化してサーフェイスの形状を取引する研究が、今回の問いに特に近いです。

文献を確認すると、使い方は三つに分かれます。デルタ加重注文フローやガンマを現物選択のシグナルにする研究、サーフェイスから配分用の分布・共分散を推定する研究、グリークスを中立化して特定のオプションリスクを取引する研究です。最後の分類には、サーフェイスの予測が当たってもスプレッド控除後に利益が消える例があり、流動性を含めた評価が結論を左右します。

> **既存報告の補足方針を確認中**
>
> 既存報告の補足方針を確認中
>
> **確認しました**
>
> 
>
> **12件のウェブサイトを検索しました**
>
> 
>
> **15件のウェブサイトを検索しました**
>
> 
>
> **25Δ通貨スキュー売り構造を整理しています**
>
> 25Δ通貨スキュー売り構造を整理しています
>
> **公開著者稿の実装内容を確認しています**
>
> 公開著者稿の実装内容を確認しています
>
> **整理し確認した25Δ通貨スキュー売りの公開実装**
>
> 
>
> **文献整理の構成を整えています**
>
> 文献整理の構成を整えています
>
> **7節構成を整理しています**
>
> 7節構成を整理しています
>
> **文献整理の7節構成を整えた**
>
> 
>
> **Refining ETF validation caveats**
>
> Refining ETF validation caveats
>
> **精緻化ETF驗證注意事項**
>
> 
>
> **Comparing source results**
>
> Comparing source results
>
> **比較したソース結果**
>
> 
>
> **5件のウェブサイトを検索しました**
>
> 
>
> 6m 53s考えました

**はい。IV-RVを必須とせず、1次・2次グリークスやボラティリティ・サーフェイスを使って売買・配分を行う研究はあります。米国セクターETFそのものを対象にした配分研究も確認できました。**

今回の問いでは、次の三つを区別すると文献の位置付けが明確になります。

| 使い方 | 具体例 | 何の収益を検証するか |
|---|---|---|
| **グリークスを予測変数にする** | Deltaで加重した注文フロー、流動性で正規化したGamma exposure | 現物株・ETFの将来リターン |
| **サーフェイスを配分モデルの入力にする** | オプションから推定した収益分布、予測IVを用いた共分散 | 現物ポートフォリオの収益・リスク |
| **サーフェイスから取引機会を選び、グリークスで曝露を設計する** | Delta/Vega中立のカレンダーストラドル、スキュー・Volga戦略 | オプション・ポートフォリオの収益 |

前回答には、**Gammaを月次の現物選択シグナルとして検証した研究**と、**サーフェイスによるセクターETF配分の直接的な研究**を追加すべきでした。以下、この二つを含め、今回の目的に近い文献を具体的な売買ルールまで整理します。

## 1．現物のセクターローテーションに直接つながる研究

### 1.1 Conlon, Cotter, Kovalenko & Post（2023）：サーフェイスから9セクターETFを配分する

**[A financial modeling approach to industry exchange-traded funds selection](https://doi.org/10.1016/j.jempfin.2023.101441)**  
*Journal of Empirical Finance*, 74, 101441.

**対象との一致度では、今回最も重要な論文です。** 米国9セクターETFのオプション価格を用いて、現物ETFの配分を決定しています。公刊版は、リスクと取引コストを考慮した後も、比較対象に対するアウト・オブ・サンプルの改善を報告しています。([pure.ul.ie](https://pure.ul.ie/en/publications/a-financial-modeling-approach-to-industry-exchange-traded-funds-s/?utm_source=chatgpt.com))

公開著者稿で確認した実装は、次のものです。

- **対象・期間**：XLB、XLP、XLE、XLF、XLI、XLK、XLU、XLY、XLV。データは2000～2020年、運用評価は2001年以降。
- **入力**：複数のストライク・満期にわたるオプション価格。
- **推定**：Hestonモデルによるリスク中立分布、リスクプレミアム変換、コピュラによる結合分布。
- **配分**：第二次確率優越〔SSD〕制約を用いた最適化。
- **運用**：月次リバランス。ETFのbid-ask spreadを用いて取引コストを評価。([wp.lancs.ac.uk](https://wp.lancs.ac.uk/finec2023/files/2023/01/FEC-2023-054-Illia-Kovalenko-1.pdf?utm_source=chatgpt.com#page=1), [wp.lancs.ac.uk](https://wp.lancs.ac.uk/finec2023/files/2023/01/FEC-2023-054-Illia-Kovalenko-1.pdf?utm_source=chatgpt.com#page=1))

構造としては、

$$
\text{各ETFのオプション・サーフェイス}
\longrightarrow
f_i^{Q}
\longrightarrow
f_i^{P}
\longrightarrow
F^{P}(R_1,\ldots,R_9)
\longrightarrow
w^{*}
$$

です。**IV-RVの大小を順位付けする必要はありません。**

この研究から引き継ぐべき点は、サーフェイスに含まれる分散・歪度・下方リスクを、**現物の配分問題に接続する手順**です。特に、$Q$ 分布をそのまま現物の期待収益分布として使わず、$P$ 分布への変換を明示している点が重要です。11ETFへの拡張では、この変換の安定性、集中度、回転率を優先して再検証するのがよいと思います。

### 1.2 Soebhag（2023）：Gammaそのものを使う現物株ロング・ショート

**[Option gamma and stock returns](https://pure.eur.nl/files/155581748/1-s2.0-S0927539823001093-main.pdf)**  
*Journal of Empirical Finance*, 74, 101442.

こちらは、**2次グリークスを実際の現物選択シグナルにした明確な例**です。

1996～2021年の米国個別株を対象に、月末のnet gamma exposure代理指標で10分位を作り、**低Gamma群を買い、高Gamma群を売って翌月保有**します。論文は両群のリターン差を月次約0.87%、単純年率換算10.44%と報告しています。これを取引費用控除後の運用収益とは扱いません。([pure.eur.nl](https://pure.eur.nl/files/155581748/1-s2.0-S0927539823001093-main.pdf?utm_source=chatgpt.com#page=2))

原著の指標を記号整理すると、

$$
G_i=
\frac{
0.01S_i^{2}
\left[
\sum_{\text{calls}}m_jOI_j\Gamma_j
-
\sum_{\text{puts}}m_jOI_j\Gamma_j
\right]
}{
ADV_{\$,i,21d}
},
$$

です。$m_j$ は契約乗数、分母は過去21営業日の平均ドル売買代金です。したがって、**原資産が1%動いた際の推計ヘッジ必要額を、現物市場の流動性に対して測った指標**になっています。([pure.eur.nl](https://pure.eur.nl/files/155581748/1-s2.0-S0927539823001093-main.pdf?utm_source=chatgpt.com#page=2))

注意すべき点は二つあります。

第一に、callを正、putを負として集計する部分には、ディーラーの保有方向に関する仮定があります。OIから実際のディーラー在庫を直接観測しているわけではありません。

第二に、著者の解釈は、低Gamma株の大きな将来変動に対する**リスク補償**です。「負のGammaだから株価が上がる」という機械的なヘッジフローの主張ではありません。([pure.eur.nl](https://pure.eur.nl/files/155581748/1-s2.0-S0927539823001093-main.pdf?utm_source=chatgpt.com#page=2))

11ETFへ応用するなら、これは週次～月次の相対収益予測として検証する候補です。ただし、個別株で得られた符号やプレミアムの大きさをETFへそのまま移す根拠はありません。

### 1.3 Hu（2014）：Deltaで加重した注文フローから現物株を選ぶ

**[Does option trading convey stock price information?](https://doi.org/10.1016/j.jfineco.2013.12.004)**  
*Journal of Financial Economics*, 111(3), 625-645.

**1次グリークスを情報抽出の重みに使う代表例**です。符号付きオプション取引量にDeltaを掛け、オプション取引から誘導される現物注文不均衡を推計します。

概念的には、

$$
Flow^\Delta_i
=
\sum_{j\in i}
m_j\Delta_j
\left(
V_j^{\text{buyer-initiated}}
-
V_j^{\text{seller-initiated}}
\right)
$$

という、株数換算の方向性フローです。原著では、マーケットメーカーが全面的にDeltaヘッジし、取引を開始する顧客はヘッジしないという仮定の下で、現物の注文不均衡を分解しています。([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0304405X13003048?utm_source=chatgpt.com))

2008年4月～2010年8月の標本で、この指標の上位五分位は下位五分位を翌日8.74bp上回ると報告しています。こちらも現在のコスト控除後期待アルファを示す数字ではありません。([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0304405X13003048?utm_source=chatgpt.com))

この設計の利点は、call買い・put買い・put売りなどを、同じ方向性曝露の尺度に変換できることです。一方、取引の買い手・売り手分類、複数脚注文、顧客自身のヘッジが識別上の課題になります。ETFへの適用では、まず短期の相対リターン予測と、リバランス時点の選択を目的変数にするのが自然です。

### 1.4 Guidolin & Wang（2023）：サーフェイス予測を共分散へ入れる

**[The empirical performance of option implied volatility surface-driven optimal portfolios](https://doi.org/10.1016/j.physa.2023.128496)**  
*Physica A*, 618, 128496.

この研究は、**サーフェイス情報を現物ポートフォリオのリスク推定に使う例**です。DJIA構成株のオプションについて、サーフェイス係数の時系列を予測し、その予測IVを最小分散配分に投入します。公開稿の共分散は、概ね

$$
\widehat{\Sigma}_{t+1}
=
\widehat D^{\,IV}_{t+1}
\widehat R^{\,hist}_{t}
\widehat D^{\,IV}_{t+1}
$$

という構造で、相関部分には過去の相関を使います。日次・週次のリバランスを検証しています。([repec.unibocconi.it](https://repec.unibocconi.it/baffic/baf/papers/cbafwp22190.pdf?utm_source=chatgpt.com#page=2))

実現ボラティリティや一部のリスク調整後指標は改善しますが、回転率増加とのトレードオフがあります。**11ETFへの初期実装としては、期待収益まで同時に推定する方法より検証対象を絞りやすい**設計です。([repec.unibocconi.it](https://repec.unibocconi.it/baffic/baf/papers/cbafwp22190.pdf?utm_source=chatgpt.com#page=2))

## 2．グリークスとサーフェイスを組み合わせたオプション戦略

### 2.1 Alexiou, Goyal, Kostakis & Rompolis（2025）：サーフェイス形状でGammaリスクを識別する

**[Pricing event risk: evidence from concave implied volatility curves](https://doi.org/10.1093/rof/rfaf016)**  
*Review of Finance*, 29(4), 963-1007.

**「サーフェイス情報と1次・2次グリークスを組み合わせる」という条件に、特に直接的に対応する研究です。**

決算発表前の短期オプションに見られる、ストライク方向の局所的なconcavity、すなわちIV曲線が上に膨らむ形状に着目します。2013～2020年の米国個別株について、決算前日から発表日までのオプション収益を比較しています。([research.ed.ac.uk](https://www.research.ed.ac.uk/files/510014292/AlexiouEtalRF2025PricingEventRisk.pdf?utm_source=chatgpt.com#page=1))

研究の核心は、Delta中立の短期・長期ATMストラドルを組み合わせ、残すリスクを変えることです。短期・長期ストラドルを $A_S,A_L$、Vegaを $\nu_S,\nu_L$、Gammaを $\Gamma_S,\Gamma_L$ とすると、数量比で、

$$
\underbrace{
A_S-\frac{\nu_S}{\nu_L}A_L
}_{\text{形成時Delta・Vega中立、Gammaを残す}}
$$

と、

$$
\underbrace{
A_L-\frac{\Gamma_L}{\Gamma_S}A_S
}_{\text{形成時Delta・Gamma中立、Vegaを残す}}
$$

を構成します。原著の短期満期は4～13日、長期満期は100～180日です。([research.ed.ac.uk](https://www.research.ed.ac.uk/files/510014292/AlexiouEtalRF2025PricingEventRisk.pdf?utm_source=chatgpt.com#page=1))

concavityがある場合、決算日の株価変動は大きい一方、**Gammaを買う側の収益は低い**という結果です。著者は、形状に含まれる情報がイベントに伴うGammaリスクの価格に現れていると解釈しています。IV水準・期間構造等を制御しても情報が残ります。([research.ed.ac.uk](https://www.research.ed.ac.uk/files/510014292/AlexiouEtalRF2025PricingEventRisk.pdf?utm_source=chatgpt.com#page=1))

この結果は、Gamma保険の売買を選ぶ材料になります。ただし、買い側の費用後収益が負という結果だけで、売り側の費用後利益を符号反転して計算することはできません。また、上式の中立性は形成時・局所的なものです。短期と長期のIVが別々に動くリスクや、大きなジャンプに対する高次の曝露は残ります。

### 2.2 Bali & Murray（2013）：Delta・Vega中立のスキュー資産

**[Does Risk-Neutral Skewness Predict the Cross Section of Equity Option Portfolio Returns?](https://digitalcommons.unl.edu/financefacpub/28/)**  
*Journal of Financial and Quantitative Analysis*, 48(4), 1145-1171.

オプション2本のロング・ショートと現物株を組み合わせ、**形成時のDeltaとVegaを中立化した“skewness asset”**を作る研究です。その収益と、サーフェイスから得られるリスク中立歪度の間に負の関係を報告しています。([digitalcommons.unl.edu](https://digitalcommons.unl.edu/financefacpub/28/?utm_source=chatgpt.com))

ここでは、

- サーフェイス由来の歪度が、取引対象を比較する情報になる。
- Delta・Vegaが、意図しない曝露を抑えるための構成比率になる。

という役割分担です。**グリークスを使って高次のリスクを取引可能な形にする**先行研究として有用です。ただし、初期Delta/Vega中立を、保有期間全体で純粋な第三モーメントだけに曝露することと同一視しない方がよいです。

### 2.3 Vasquez（2017）：期間構造で短期ストラドルを選ぶ

**[Equity Volatility Term Structures and the Cross Section of Option Returns](https://doi.org/10.1017/S002210901700076X)**  
*Journal of Financial and Quantitative Analysis*, 52(6), 2727-2754.

各銘柄の

$$
Slope_i=IV_{i,\mathrm{long}}-IV_{i,\mathrm{short}}
$$

で順位を作り、**傾きが高い銘柄の短期ATMストラドルを買い、低い銘柄のストラドルを売る**戦略を検証しています。高傾斜群の将来ストラドル収益が高いという結果です。([cambridge.org](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/equity-volatility-term-structures-and-the-cross-section-of-option-returns/F0A40E99FD2458367DD9A56A89783D38?utm_source=chatgpt.com))

公開著者稿では、長期オプションは傾きの計算に用い、実際に収益を測るのは約1か月の短期ストラドルです。したがって、これは**期間構造をシグナルにした銘柄間のオプション選択**であり、長短満期を同時に売買するカレンダースプレッドとは構成が異なります。([efmaefm.org](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2015-Amsterdam/papers/EFMA2015_0530_fullpaper.pdf?utm_source=chatgpt.com#page=1))

11セクターETFなら、各ETFの短期ストラドル間の相対価値戦略へ接続できます。ただし、この結果から「傾きの高いETF現物を買う」という結論は直接には導けません。

### 2.4 Bernales & Guidolin（2014）：サーフェイスの変化を予測して取引する

**[Can we forecast the implied volatility surface dynamics of equity options? Predictability and economic value tests](https://doi.org/10.1016/j.jbankfin.2014.06.002)**  
*Journal of Banking & Finance*, 46, 326-342.

個別株のサーフェイスをmoneynessと満期の関数で表し、その係数を時系列モデルで予測します。S&P 500オプションのサーフェイス動学も予測情報に加え、**ストラドルやDeltaヘッジ付きオプションを売買する**研究です。([repositorio.uchile.cl](https://repositorio.uchile.cl/bitstream/handle/2250/126570/Can-we-forecast-the-implied-volatility-surface-dynamics-of-equity-opinion-predictability-and-economic-value-test.pdf?isAllowed=y&sequence=1&utm_source=chatgpt.com#page=1))

実務上重要なのは費用評価です。予測力と費用前の利益は認められる一方、**quoted spreadの50%を実効スプレッドとする費用仮定でも、検証した売買戦略の平均利益は負**になります。([repositorio.uchile.cl](https://repositorio.uchile.cl/bitstream/handle/2250/126570/Can-we-forecast-the-implied-volatility-surface-dynamics-of-equity-opinion-predictability-and-economic-value-test.pdf?isAllowed=y&sequence=1&utm_source=chatgpt.com#page=1))

これは、サーフェイス予測を戦略化した明確な研究であると同時に、**統計的予測力を収益化する際の制約を示した研究**でもあります。ETF現物への情報利用と、オプションを直接売買する利用とで、必要な予測精度が違うことを示唆します。

### 2.5 Ravagli（2024）：Vanna・Volgaとサーフェイスを使う実務戦略

**[Harvesting the FX skew premium](https://www.risk.net/cutting-edge/7959625/harvesting-the-fx-skew-premium)**  
*Risk, Cutting Edge*, 2024年6月。JPMorganのLorenzo Ravagliによる実務研究。

株式以外も含めるなら、**Vanna・Volgaまで明示した戦略設計と損益分析**として参考になります。

| 構造 | グリークスの使い方 | 論文内の評価 |
|---|---|---|
| 3か月・25Δのcall/putを使うスキュー戦略 | 開始時にVegaを揃え、日次Deltaヘッジ。Vannaやスキュー感応度で損益を分析 | 取引コストを織り込むバックテスト |
| ATMストラドル対OTMストラングルの等Vega構成 | Volga、Vanna、Gamma、Vegaとサーフェイス変化への感応度を分析 | 主に損益分解。該当実験はゼロ費用 |

この研究では、Vanna・Volgaだけでなく、**skew-vega、fly-vega、期間構造効果を含めることで損益説明が改善**します。([risk.net](https://www.risk.net/ja/node/7959625?utm_source=chatgpt.com))

Vannaを持つ構造の損益を考える際、spotとIVの**相関だけでなく共分散**を扱う点も重要です。相関が同じでも、spot volatilityとvol-of-volの大きさが変われば、Vanna項の寄与は変わります。([risk.net](https://www.risk.net/ja/node/7959625?utm_source=chatgpt.com))

これは、Vanna・Volgaへの曝露を投資対象として設計する実例です。一方、集計ディーラーVannaやCharmからETF現物の方向を予測する戦略については、今回確認した一次資料の範囲では、上記のDeltaフローやGammaソートほど明確な検証例を確認できませんでした。

## 3．文献から読み取れる、グリークスの役割の違い

以上を整理すると、同じ「グリークスを使う」でも、戦略上の意味はかなり異なります。

| 情報 | 主な役割 | 対応する研究 |
|---|---|---|
| **Delta × 符号付き取引量** | オプション取引の方向情報を現物株数に換算する | Hu |
| **Gamma × 推計在庫 ÷ 流動性** | ヘッジ需要と、それに伴うリスク特性を測る | Soebhag |
| **Delta/Vega中立化** | 方向・IV水準への曝露を抑え、別のリスクを取り出す | Bali-Murray、Alexiou et al. |
| **Delta/Gamma中立化** | 局所的なspotリスクを抑え、Vega側の曝露を残す | Alexiou et al. |
| **Vanna・Volga、skew/fly感応度** | spot-vol共変動やサーフェイス変形への曝露を設計・説明する | Ravagli |
| **サーフェイス全体** | 収益分布・共分散を推定し、現物配分を決める | Conlon et al.、Guidolin-Wang |

ここから得られる設計上の要点は、**グリークスの大きさだけでは売買方向は決まらない**ことです。

現物の方向情報を抽出するなら、グリークスに**誰のポジション・どちら向きのフローか**を掛ける必要があります。オプションの相対価値を取引するなら、グリークスに**どのサーフェイス変化を予想するか**を対応させる必要があります。両者を区別すると、特徴量の設計とバックテストの目的変数が明確になります。

## 4．米国11セクターETFに応用するなら、何から着手するか

以下は文献の結果そのものではなく、**今回の調査に基づく検証設計の提案**です。

### 第一段階：サーフェイスによる現物配分を独立に検証する

最初の比較対象は、Conlon et al.型の分布ベース配分と、Guidolin-Wang型の共分散ベース配分です。

期待収益の推定とリスク推定を最初から一つにまとめるより、まず、

1. 過去リターンだけを使う配分。
2. サーフェイス情報をリスク推定に追加した配分。
3. サーフェイスから期待収益・下方分布も推定した配分。

を比較すると、追加情報がどこで効いているかを判断できます。ETFごとのウェイト上限と回転率制約を共通にして比較するのが適切です。

### 第二段階：DeltaフローとGammaを追加の現物予測変数にする

指標は、二つの経路で作れます。

- **ETF自身のオプションから作る指標**：セクター単位のオプション需給を捉える。
- **構成銘柄の指標を集約する方法**：企業レベルの情報をセクター特性へ変換する。

後者では、構成銘柄の指標を保有比率で平均した値は「セクターの特性値」です。それを、ETF市場に流れ込むヘッジ必要額の実測値と扱わないことが重要です。

また、Deltaフローの短期予測とGammaの月次リスクプレミアムは別々に検証します。少なくとも日次、週次、月次で予測力と回転率を比較し、採用する時間軸をデータで決めるべきです。

### 第三段階：流動性を三つの場所で使う

| 流動性の用途 | 評価するもの | 戦略への反映 |
|---|---|---|
| **情報の信頼性** | オプションのspread、quoteの鮮度、利用可能なstrike・満期 | サーフェイス推定への重み、シグナル採用条件 |
| **ヘッジ需要の相対的な大きさ** | Gamma等から推定した必要売買額と現物の売買代金・板厚 | フローの影響度、条件付き予測 |
| **収益化の可能性** | ETF・オプションそれぞれのspread、価格インパクト、再ヘッジ費用 | 取引閾値、ポジション量、リバランス頻度 |

ETF現物だけを売買する場合でも、オプション市場の流動性は**入力データの品質**を通じて重要です。オプションを直接売買する場合は、それに加えてサーフェイスの予測変化が取引コストを上回る必要があります。

例えば、サーフェイスの変化をIV単位で測るなら、bid-ask spreadをVegaで換算したIVの不確実性幅と比較する、という検証が考えられます。GammaをADVで正規化する場合は、Gammaの効果と流動性単独の効果も分離して評価します。

## 読む優先順位

**現物11セクターETFのローテーションが主目的なら、Conlon et al.（2023）→ Soebhag（2023）→ Hu（2014）→ Guidolin & Wang（2023）**の順が、配分・方向予測・リスク推定へ接続しやすいと思います。

**1次・2次グリークスとサーフェイスの関係を、取引構造まで含めて理解するなら、Alexiou et al.（2025）→ Bali & Murray（2013）→ Ravagli（2024）**が適しています。

今回確認した範囲では、11セクターETF全てを対象に、Delta・Gamma・Vanna・Volga、サーフェイス、流動性を一括して投入し、コスト控除後のアウト・オブ・サンプル成績を示した一本の研究は確認できませんでした。しかし、**9セクターETFへの直接的な配分実証と、各グリークス・サーフェイス情報を戦略化した研究は揃っています。** 研究を進める際は、この各部分を再現したうえで、情報を追加するごとの改善を検証する構成が最も評価しやすいです。

---

**Sources:**

- [A financial modeling approach to industry exchange-traded funds selection](https://pure.ul.ie/en/publications/a-financial-modeling-approach-to-industry-exchange-traded-funds-s/?utm_source=chatgpt.com)
- [# A Financial Modeling Approach to Industry Exchange-Traded Funds Selection](https://wp.lancs.ac.uk/finec2023/files/2023/01/FEC-2023-054-Illia-Kovalenko-1.pdf?utm_source=chatgpt.com#page=1)
- [EUR Research Information Portal](https://pure.eur.nl/files/155581748/1-s2.0-S0927539823001093-main.pdf?utm_source=chatgpt.com#page=2)
- [Does option trading convey stock price information?](https://www.sciencedirect.com/science/article/pii/S0304405X13003048?utm_source=chatgpt.com)
- [The Empirical Performance of Option Implied Volatility Surface-Driven Optimal Portfolios*](https://repec.unibocconi.it/baffic/baf/papers/cbafwp22190.pdf?utm_source=chatgpt.com#page=2)
- [Pricing event risk](https://www.research.ed.ac.uk/files/510014292/AlexiouEtalRF2025PricingEventRisk.pdf?utm_source=chatgpt.com#page=1)
- ["Does Risk-Neutral Skewness Predict the Cross Section of Equity Option" by Turan G. Bali and Scott Murray](https://digitalcommons.unl.edu/financefacpub/28/?utm_source=chatgpt.com)
- [Equity Volatility Term Structures and the Cross Section of Option Returns | Journal of Financial and Quantitative Analysis](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/equity-volatility-term-structures-and-the-cross-section-of-option-returns/F0A40E99FD2458367DD9A56A89783D38?utm_source=chatgpt.com)
- [# Equity Volatility Term Structures and the Cross-Section of Option Returns](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2015-Amsterdam/papers/EFMA2015_0530_fullpaper.pdf?utm_source=chatgpt.com#page=1)
- [Journal of Banking & Finance 46 (2014) 326–342](https://repositorio.uchile.cl/bitstream/handle/2250/126570/Can-we-forecast-the-implied-volatility-surface-dynamics-of-equity-opinion-predictability-and-economic-value-test.pdf?isAllowed=y&sequence=1&utm_source=chatgpt.com#page=1)
- [Harvesting the FX skew premium](https://www.risk.net/ja/node/7959625?utm_source=chatgpt.com)

## Response:
2026/12/8 23:59:59 · gpt-6-pro

データ取得の要件として、戦略ごとに「サーフェイスに加えて必須の情報」と「精度を高める追加情報」を整理します。特に、固定満期・固定デルタのIV面だけで実装できる研究と、実際の契約別気配・建玉・約定履歴が必要な研究を確認します。

取得要件の分岐が明確になりました。ガンマによる選択には日次の契約別建玉で足りますが、デルタ加重注文フローには約定時の気配と売買方向の情報が必要です。また、固定30日・25Δなどの補間サーフェイスでは、保有した同一契約の損益を追えないため、オプションを売買する戦略には実契約別の価格履歴も必要になります。

もう一点、サーフェイスの加工方法も取得前の確認事項です。平滑化された面では、callとputの価格差や決算前の短期曲線の局所形状が失われる可能性があります。LSEGの公式仕様にも週次オプションの採否、古い気配の許容、価格の代替処理があるため、IV値に加えて算定設定と元の気配を取得できるかが重要です。

> **Defining required data feeds**
>
> Defining required data feeds
>
> **定義した必要なデータフィード**
>
> 
>
> **Defining data-package mapping**
>
> Defining data-package mapping
>
> **定義したデータパッケージ対応関係**
>
> 
>
> **Clarifying replication scope**
>
> Clarifying replication scope
>
> **Scoping benchmark data**
>
> Scoping benchmark data
>
> **複製範囲とベンチマークデータを明確化した**
>
> 
>
> **Refining option-chain coverage**
>
> Refining option-chain coverage
>
> **Scoping full-maturity data**
>
> Scoping full-maturity data
>
> **拡張したオプションチェーンと全満期データを調査**
>
> 
>
> **7件のウェブサイトを検索しました**
>
> 
>
> **Defining required pricing fields**
>
> Defining required pricing fields
>
> **定義した価格情報の必須項目**
>
> 
>
> **Reading primary sources**
>
> Reading primary sources
>
> **取得データ仕様を整理する**
>
> 取得データ仕様を整理する
>
> **一次資料を読み取り取得データ仕様を整理した**
>
> 
>
> **Clarifying NetGamma definition**
>
> Clarifying NetGamma definition
>
> **NetGammaの定義を明確化した**
>
> 
>
> 4m 56s考えました

**多くの戦略を共通のデータ基盤で比較するなら、サーフェイスに加えて、①現物の価格・配当込みリターン・出来高、②実契約別のオプション気配・建玉、③価格計算に使う金利・配当・契約仕様を取得するのが基本です。**  
そのうえで、**Delta注文フロー戦略には約定データ、決算イベント戦略には企業別の決算日時**を追加します。

取得範囲を決めるうえで最も大きな分岐は、次の二つです。

- **オプション情報からETF現物の配分を決める**：日次データを中心に構築可能。
- **オプション自体も売買する**：同一の実在契約を追跡できるbid/ask履歴と、ヘッジ・費用・決済に関する情報も必要。

以下、データの発注・取得依頼に使えるよう、戦略ごとの必須項目と共通データ仕様に分けます。ここでの「必須」は、基本的な戦略の実装に必要という意味です。論文内の全ての統計検証を再現するための財務データ等は、別途区別しています。

## 1．最初に確認すること：「サーフェイス」に何が含まれているか

同じ「サーフェイス」という名称でも、取得できる情報には大きな差があります。

| 確認項目 | 取得仕様として確認する内容 | 戦略への影響 |
|---|---|---|
| **実契約か、補間グリッドか** | 実際の満期・ストライク別IVか、30日・25Δなどの合成ノードか | 合成ノードだけでは、保有した同一契約の損益を追えない |
| **過去履歴** | 日次履歴の開始日、ETF別・満期別の欠損状況 | 現在の面だけではバックテストできない |
| **座標の定義** | Strike、$K/S$、$K/F$、spot delta、forward delta等 | 指標の比較、実契約への対応、Greeks計算に影響 |
| **call/putの区別** | call面・put面が独立か、一つの面に統合されているか | call-put IV差を使う研究を再現できるかが変わる |
| **気配の種類** | mid-IVのみか、bid-IV・ask-IVもあるか | 費用評価と価格情報の信頼性を判断できるかが変わる |
| **観測時刻** | オプション、現物、IV・Greeksの計算時刻 | 非同期による見かけの予測力を避けるために必要 |
| **加工方法** | 平滑化、補間・外挿、古い気配の利用、価格の代替処理 | 局所的な曲率やcall-put差が失われる可能性がある |
| **算定入力** | spot、forward、金利、配当、borrow、算定モデル | 分布復元やGreeks再計算の可否が変わる |

例えばOptionMetricsは、**実契約別の価格・Greeks・OIと、固定満期の標準化サーフェイスを別の内容として説明**しています。公開資料にある標準面は10日～2年、Deltaは10～90の5刻みです。サーフェイスがあるからといって、短期の実契約データも含まれるとは限りません。([optionmetrics.com](https://optionmetrics.com/united-states/?utm_source=chatgpt.com), [optionmetrics.com](https://optionmetrics.com/wp-content/uploads/2024/03/OM_IvyDB-US_Flyer_WEB_REV.pdf?utm_source=chatgpt.com))

特に重要なのは、**今日の30日・25Δと、明日の30日・25Δは、同じオプション契約ではない**ことです。固定ノードの変化は予測変数になりますが、その変化だけで実際のオプション保有損益を測ることはできません。

## 2．戦略別に必要な追加データ

### 2.1 ETF現物の配分・選択に使う戦略

| 戦略・研究 | サーフェイス以外に必要な情報 | 基本頻度 | 取得時の重要点 |
|---|---|---|---|
| **Conlon et al.：分布推定→セクターETF配分** | ETFとS&P 500の価格・リターン履歴、金利・配当・forward前提、取引費用。原著に沿う場合はSPXのオプション面と元契約情報 | 日次 | $Q\rightarrow P$変換とETF間の依存構造に履歴が必要 |
| **Guidolin-Wang：予測IV→共分散→最小分散配分** | 現物リターン履歴、実行価格、コスト。**原著のOI加重を再現するなら契約別OI** | 日次 | 固定ATM IV等に簡略化すればOIを省けるが、原著とは別仕様 |
| **Xing等：スキュー情報→現物選択** | 現物リターン、put/callの区別、strike/spotまたは対応する座標、流動性情報 | 日次 | 固定25Δ等で近似するか、原著の契約選択を再現するかで必要データが変わる |
| **An／Cremers-Weinbaum：call/put IV変化・乖離** | **call/put別IVまたは元のbid/ask**、同一strike・満期の対応、配当・borrow等の前提 | 日次 | 単一の整合的な面へ統合すると、使いたい差が消える場合がある |
| **Soebhag：Gammaによる現物選択** | **実契約別OI、Gamma、契約乗数、同期spot、現物売買代金**、現物リターン | 日次 | 契約別Gammaは自分で計算してもよい。tickは必須ではない |
| **Hu：Delta加重注文フロー** | **約定価格・数量・時刻、約定時気配、約定時Delta**、現物価格・出来高 | 約定別→日次等へ集計 | 日次call/put出来高やOIでは代用できない |
| **Gamma条件付き日中売買** | Gamma関連データに加え、現物の日中価格・spread | 日中 | 週次配分用の日次データだけでは日中戦略を評価できない |

Conlon型では過去の現物リターンがリスク変換・依存構造の推定に使われます。Guidolin-Wang型では、予測IVの集計にOI、相関には過去の現物リターンを使うため、**「IV面があるので現物履歴やOIは不要」とはなりません**。([wp.lancs.ac.uk](https://wp.lancs.ac.uk/finec2023/files/2023/01/FEC-2023-054-Illia-Kovalenko-1.pdf?utm_source=chatgpt.com#page=1), [repec.unibocconi.it](https://repec.unibocconi.it/baffic/baf/papers/cbafwp22190.pdf?utm_source=chatgpt.com#page=2))

### 2.2 オプション自体を売買する戦略

| 戦略・研究 | 追加で必要な情報 | 基本頻度 | 特に不足しやすいもの |
|---|---|---|---|
| **Vasquez：期間構造によるストラドル選択** | 短期ATM call/putの契約別bid/ask、実満期・strike、現物価格、満期時価格、volume/OI | 日次 | 同一契約の形成時から満期までの追跡 |
| **Bali-Murray：Delta/Vega中立のスキュー資産** | 売買する2本の契約別価格、Delta/Vega、現物価格・売買費用 | 日次 | 構成比率を計算する時点のGreeksと契約乗数 |
| **Bernales-Guidolin：サーフェイス予測による売買** | 売買契約のbid/ask、Deltaヘッジ用現物価格。原著VARXにはS&P 500の面も必要 | 日次 | 予測した固定ノードを、保有する実契約へ対応させる情報 |
| **Alexiou et al.：イベント前の曲率・カレンダーストラドル** | **決算日時、短期・長期の実契約気配、Delta/Gamma/Vega、同期spot** | 日次＋イベント時刻 | 4～13日と100～180日の実満期、ATM近傍の細かい価格情報 |
| **Ravagli：Vanna/Volga・スキュー取引** | 売買する契約価格、ヘッジ価格、価格モデル入力、Greeksの定義。FX原著の再現ならFX固有の入力 | 日次 | IV変化に対して面をどう動かすかという規約、ヘッジ・資金調達費用 |

Vasquezの公開稿では、長期オプションをシグナル計算に使い、約1か月の短期契約を保有します。Alexiou et al.では、短期4～13日と長期100～180日の実契約を組み合わせています。**固定1か月・3か月の面だけでは、これらの売買構成をそのまま再現できません。**([efmaefm.org](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2015-Amsterdam/papers/EFMA2015_0530_fullpaper.pdf?utm_source=chatgpt.com#page=1), [research.ed.ac.uk](https://www.research.ed.ac.uk/files/510014292/AlexiouEtalRF2025PricingEventRisk.pdf?utm_source=chatgpt.com#page=1))

## 3．まず取得する共通データ

### A．現物データ：価格計算用と収益計算用を分ける

**対象は11セクターETFに加えて、SPY、SPX。60/40比較まで行うならIEFも追加**する構成を勧めます。

| 取得項目 | 用途 | 優先度 |
|---|---|---|
| **未調整の現物価格** | strikeとの対応、moneyness、オプション価格・Greeks計算 | 必須 |
| **サーフェイスと同時刻のspot** | オプションと現物の同期 | 必須 |
| **配当再投資込みリターン／Total Return系列** | 戦略収益、相関、ベンチマーク比較 | 必須 |
| **日次出来高・ドル売買代金** | Gammaの正規化、流動性条件、売買容量 | 必須 |
| **Open・Close等の実行価格** | 1～2営業日ラグ後の売買価格 | 必須 |
| **分配金・権利落ち日・分割履歴** | 価格とリターンの整合、契約調整 | 必須 |
| bid/ask・気配数量 | 実測spreadによる費用・容量評価 | 推奨 |
| 日中価格・気配 | 日中戦略、細かなヘッジ・執行検証 | 該当戦略のみ |

**調整済み価格を、過去の実際のstrikeとそのまま組み合わせない**ようにします。保存上は、オプション評価用のspotと、運用成績用のTotal Returnを別に持つのがよいです。

従来の設定である**ETF現物の片道10bps、実行ラグ1～2営業日**を置く初期検証なら、過去のETF bid/askがなくても計算を開始できます。ただし、Gamma指標に必要な現物売買代金は残ります。

### B．実契約別の日次オプション・チェーン

**戦略群を広げるうえで、最も優先度の高い追加取得です。** OIだけを別に取るより、気配と契約仕様を同じ契約IDで結合できることが重要です。

| データ群 | 取得する項目 |
|---|---|
| **契約の識別** | 原資産ID、契約ID、ticker/root、call/put |
| **契約条件** | strike、実満期、最終取引日、契約乗数、deliverable |
| **価格** | timestamp付きbid、ask。可能ならNBBOと各size |
| **市場活動** | 契約別volume、契約別OI |
| **価格計算結果** | IV、Delta、Gamma、Vega、Theta。取得できないものは再計算 |
| **同期する現物情報** | 計算に使ったspot、可能なら現物bid/askと時刻 |
| **契約属性** | American/European、現金決済／現物受渡し、AM/PM決済等 |
| **品質・履歴** | 欠損・stale・非標準契約の識別、訂正情報、満期済み契約の履歴 |

取得範囲は、**現在上場している契約だけでなく、過去に上場していた契約を含める**必要があります。Gammaをチェーン全体で集計するなら、満期やstrikeの収録範囲も固定して確認します。

標準契約の乗数を使える場面は多いですが、企業行動等による調整契約も存在します。OCCもETFオプションの契約条件・権利行使仕様を定めているため、契約マスターを価格と一緒に確保するのが適切です。([theocc.com](https://www.theocc.com/clearance-and-settlement/clearing/etf-options?utm_source=chatgpt.com))

**日次の契約別チェーンがあれば、Soebhag型Gamma、OI加重共分散、複数のオプション売買戦略に共通利用できます。**

### C．金利・配当・forwardなどの価格計算入力

これらは、**既に計算されたIVを順位付けするだけなら省ける場合があります**。一方、次の処理を行うには必要になります。

- 固定Deltaノードをstrikeへ変換する。
- オプション価格・リスク中立分布を復元する。
- Heston等を価格に校正する。
- Delta、Gamma、Vanna、Volga等を再計算する。
- call/putの価格差を、配当や借株要因と分けて扱う。

| 取得項目 | 必要な内容 |
|---|---|
| **USD金利曲線／割引係数** | 各評価日・満期に対応するzero rateまたはdiscount factor |
| **spot・forward** | 面の算定に使った値と、その時刻 |
| **配当・ETF分配金** | 権利落ち日、金額、当時の予想・発表済み情報 |
| **borrow／carry前提** | 借株・repo相当の扱い、算定に用いた値またはモデル |
| **モデル・計算規約** | American処理、離散配当、day count、年率化、Delta定義 |
| **Greek単位** | 1株当たりか1契約当たりか、VegaがIVの1.00変化か1vol pointか |

配当については、**実際に支払われた履歴**と、**その時点で知られていた将来配当予想**を分けて取得できるかが重要です。後から確定した配当を過去の予想として使うと、価格校正や予測検証の前提が変わります。

なお、**Vanna・Volga・Charmを独立したデータ商品として必ず購入する必要はありません**。モデル入力と規約が揃えば算出できます。ただし、単一のサーフェイス断面から、その後の面の動き方まで一意に決まるわけではありません。標準的なモデルGreekと、面の変形を含む感応度を区別します。

### D．ベンチマーク・キャッシュ・構成情報

ユーザーの比較対象に合わせるなら、次も共通データとして必要です。

| 比較・拡張 | 必要な情報 |
|---|---|
| **11ETF Equal Weight** | 各ETFのTotal Return、投資可能開始日 |
| **11セクター Cap Weight** | 時点別のセクター指数ウェイト、または浮動株調整時価総額 |
| **S&P 500との比較** | 価格指数SPXと、配当込みTotal Return系列 |
| **60/40比較** | IEFの価格・Total Return・分配金 |
| **候補ゼロ時のキャッシュ** | 採用するキャッシュ運用リターン系列 |
| **構成銘柄からの指標集約** | ETF構成銘柄・保有比率の履歴、銘柄ID・セクター分類履歴 |

**Cap Weightの構築にETFのAUMを使うと、セクターの株式時価総額による配分とは別のものになります。** 取得依頼では、「ETF純資産額」ではなく「セクター指数の時点別ウェイト」等を指定してください。

ETF自身のサーフェイスを直接使う段階では、構成銘柄全ての価格やオプション面は必須ではありません。

## 4．特定の戦略で追加するデータ

### 4.1 Hu型Delta注文フロー：日次OI・出来高からは作れない

必要なのは、**オプションがどちら向きに取引されたかを、取引時のDeltaで重み付けできる情報**です。原著も符号付き約定をDelta加重しています。([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0304405X13003048?utm_source=chatgpt.com))

取得依頼は、次の組み合わせになります。

| 項目 | 必要な理由 |
|---|---|
| 約定日時・sequence ID | 当時の気配と対応付ける |
| 契約ID、約定価格・数量 | 方向・数量の測定 |
| **約定時のbest bid/ask** | 買い主導／売り主導の推定 |
| **約定時Delta、または計算入力** | 方向性曝露の株数換算 |
| trade condition・取消／訂正情報 | 特殊約定や遅延報告を扱う |
| 複数脚取引の識別情報 | 各脚を独立した方向性取引として誤認する問題を抑える |
| 契約乗数 | contractsとsharesの換算 |

**約定データに、その時点のNBBOとDeltaが付属していれば、全quote更新履歴を別途購入せずに開始できる可能性があります。** CboeのOption Trades仕様には、この種の約定・気配・追加計算値が掲載されています。([datashop.cboe.com](https://datashop.cboe.com/option-trades?utm_source=chatgpt.com), [datashop.cboe.com](https://datashop.cboe.com/documents/Option_Trades_File_Specification.pdf?utm_source=chatgpt.com))

代替として、ベンダーの「Delta加重・売買方向付きフロー」を使うこともできます。その場合は、分類方法、約定時Deltaか日末Deltaか、複数脚の扱い、対象取引所を確認します。

現物側の全約定・気配履歴は、Huの**現物注文不均衡の分解まで再現する場合**に追加します。オプション由来フローだけを現物予測に使う初期検証なら、現物日次価格・出来高から始められます。

### 4.2 Soebhag型Gamma代理指標と、実ディーラー在庫は別の要件

Soebhag型の代理指標なら、契約別OIとGammaを中心に作れます。原著はこれを現物の平均ドル売買代金で正規化しています。([pure.eur.nl](https://pure.eur.nl/files/155581748/1-s2.0-S0927539823001093-main.pdf?utm_source=chatgpt.com#page=2))

一方、**実際のディーラーGamma・Vanna・Charmを測る**には、追加で次が必要です。

- 参加者区分別・契約別の保有方向と数量。
- または、初期在庫と、その後のbuy/sell・open/closeフロー。
- 失効、権利行使、割当、契約調整の更新情報。
- 対象取引所の範囲。

参加者別フローがあっても、それだけで在庫が確定するわけではありません。例えばCboe Open-Closeは参加者区分・売買・建閉を提供しますが、対象はCboe系列取引所です。**全市場のディーラー在庫と同一ではない**ことを取得仕様に明記します。([datashop.cboe.com](https://datashop.cboe.com/cboe-options-open-close-volume-summary?utm_source=chatgpt.com))

最初はOIベースの代理指標を構築し、実在庫推定は別の追加モジュールとする方が、データ要件を管理しやすいです。

### 4.3 Alexiou型イベント戦略：決算日と短期の元データ

最低限、企業ごとに次を取得します。

- **決算発表日時、または寄り前／引け後の区分**。
- 当時知られていた予定日と、その変更履歴。
- 決算前後の短期・長期オプション気配。
- 短期実満期のATM近傍を十分に細かく観測できるstrike別データ。
- ETFへ集約するなら、構成銘柄・保有比率履歴。

原著は引け後発表なら翌営業日をイベント日とするため、日付だけのデータでは対応を誤る可能性があります。また、この研究の対象は個別企業の決算です。**ETFの面だけで原著の検証を再現することはできません。**([research.ed.ac.uk](https://www.research.ed.ac.uk/files/510014292/AlexiouEtalRF2025PricingEventRisk.pdf?utm_source=chatgpt.com#page=1))

EPS予想、実績、アナリスト予想分散、財務諸表等は、説明力の追加や原著の回帰統制には有用ですが、基本的な曲率シグナルの構築で全てが必須というわけではありません。

### 4.4 オプション売買の費用・資本条件

オプション戦略の成績を比較するなら、マーケットデータに加えて運用条件も揃えます。

- 各脚のspread、手数料。
- 現物ヘッジのspread・売買費用。
- short stockが発生する場合の借株料・調達可否。
- 資金調達金利、short proceedsの扱い。
- 初期・維持証拠金、評価する運用資本の定義。
- 早期行使・割当・満期決済の処理方針。

**ETF現物の片道10bpsを、オプションの各脚とDeltaヘッジへそのまま適用しない**ようにします。Bernales-Guidolinの研究でも、サーフェイス予測に基づく費用前の利益が、spreadを考慮すると失われています。([repositorio.uchile.cl](https://repositorio.uchile.cl/bitstream/handle/2250/126570/Can-we-forecast-the-implied-volatility-surface-dynamics-of-equity-opinion-predictability-and-economic-value-test.pdf?isAllowed=y&sequence=1&utm_source=chatgpt.com#page=1))

RavagliのFX戦略を原著どおり再現する場合は、さらにFX spot、forward pointsまたは両通貨金利、premium-adjusted Deltaの有無、ATM定義、expiry cut、通貨別休日暦が必要です。手法だけをETFに応用するなら、FXデータの取得は不要です。

## 5．頻度・履歴・時刻についての取得条件

### 日次を標準とし、必要な戦略だけ日中へ拡張する

週次判断、1～2営業日ラグ、2週間程度の保有評価を中心にするなら、**初期取得は日次の履歴を標準にする**のがよいです。

| データ | 推奨する取得頻度 |
|---|---|
| サーフェイス、実契約別気配・OI・Greeks | 日次・同期したsnapshot |
| 現物価格・Total Return・出来高 | 日次 |
| 金利・forward・配当予想 | 日次または更新履歴 |
| 構成銘柄・保有比率 | 日次が望ましい。少なくとも変更日・有効期間 |
| Delta注文フロー用データ | 約定別、または定義の明確な集計済みフロー |
| 日中Gamma戦略・執行検証 | 現物の日中価格・気配。初期段階では1分足等も候補 |

Conlon型やGuidolin-Wang型には、おおむね1年の推定窓を使う仕様があります。**1年分だけ取得すると、最初のモデル推定でデータを使い切り、その後の検証期間が残りません。** 履歴は取得可能な最長期間を確認するべきです。([wp.lancs.ac.uk](https://wp.lancs.ac.uk/finec2023/files/2023/01/FEC-2023-054-Illia-Kovalenko-1.pdf?utm_source=chatgpt.com#page=1), [repec.unibocconi.it](https://repec.unibocconi.it/baffic/baf/papers/cbafwp22190.pdf?utm_source=chatgpt.com#page=2))

11ETFの共通期間には実在履歴の制約もあります。XLCは2018年6月設定なので、11本の共通検証はそれ以降となり、オプションの有効な履歴開始はさらに別途確認が必要です。旧9ETFの長期検証と、11ETF共通期間の検証を分ける設計が適しています。([ssga.com](https://www.ssga.com/us/en/intermediary/etfs/state-street-communication-services-select-sector-spdr-etf-xlc?utm_source=chatgpt.com))

### 「何日の値か」と「いつ利用可能だったか」を別に確認する

保存したい時刻情報は、少なくとも以下です。

- 観測時刻：`observation_timestamp`
- 利用可能になった時刻：`available_at`
- OIの基準日：`oi_asof_date`
- 現物価格の観測時刻
- データ訂正・版の情報

これらの列名は、取得仕様を示す一般名です。ベンダー固有のフィールド名ではありません。

Cboeの例では、EOD製品でもIV・Greeksは15:45 ET側の計算です。また、OIは通常、前夜OCCの値を翌営業日開始時から使用します。**日付が同じだから全項目が同時点、とは限りません。**([datashop.cboe.com](https://datashop.cboe.com/option-eod-summary?utm_source=chatgpt.com), [datashop.cboe.com](https://datashop.cboe.com/faqs?utm_source=chatgpt.com))

1～2日の実行ラグを置いても、同じ日のsurfaceとspotの不整合は価格・moneyness計算に残るため、同期の確認は必要です。

## 6．LSEG等への照会で、特に確認すべき仕様

LSEGのIPA ETIサーフェイス公式仕様には、SVI/SSVI、price side、timestamp、週次オプションの採否、気配のstaleness、価格fallback等の設定があります。掲載仕様では、週次オプションの利用はデフォルトFalse、最小満期は7日、stalenessの許容も設定されています。**短期イベントの形状やcall/put情報を使う場合は、取得した面の生成条件を保存する必要があります。**([developers.lseg.com](https://developers.lseg.com/en/api-catalog/refinitiv-data-platform/refinitiv-data-platform-apis/documentation/manuals-and-guides/ipa-volatility-surfaces/ipa-volatility-surfaces-eti?utm_source=chatgpt.com))

したがって、ベンダーには次の質問をそのまま送れる形にしておくとよいです。

1. **11ETFおよびSPX/SPYについて、過去の日次サーフェイスを取得できるか。銘柄・満期・ノード別の履歴開始日と欠損率はどうか。**
2. **サーフェイスは実満期・実strikeか、固定tenor・固定Deltaの補間面か。**
3. **callとputの情報は独立に残るか。元の契約別bid/ask・IVへ遡れるか。**
4. **実契約別OI、volume、Delta/Gamma/Vega、契約ID・乗数・deliverableを取得できるか。**
5. **オプション気配、現物価格、IV・Greeksは何時点か。短縮取引日と夏時間をどう扱うか。**
6. **OIはいつの建玉を表し、いつ利用可能だった値か。**
7. **面の算定に使ったspot、forward、金利、配当・borrow前提を履歴で取得できるか。**
8. **週次満期・4～13日の短期契約、ATM近傍の元のstrike別データを取得できるか。**
9. **補間・外挿・平滑化、古い気配やlast priceの代替利用を識別できるか。**
10. **Deltaフロー用に、約定・約定時NBBO・約定時Deltaを一組で取得できるか。**
11. **過去に満期を迎えた契約、調整契約、銘柄変更を含めて追跡できるか。**
12. **過去データは当時の値か、現在のモデルで再計算した値か。訂正履歴と配信時刻は分かるか。**

## 推奨する取得順序

今回の用途では、次の順序を勧めます。

| 段階 | 取得するもの | 構築できる戦略群 |
|---|---|---|
| **第1段階：共通基盤** | 11ETF＋市場参照のsurface履歴、同期spot、Total Return、volume、金利・配当、ベンチマーク情報 | スキュー・期間構造・IV変化による現物選択、共分散配分、分布配分の基本形 |
| **第2段階：契約別日次データ** | 全契約のbid/ask・OI・Greeks・契約マスター | Gamma選択、原著に近いOI加重配分、ストラドル・スキュー・カレンダー戦略 |
| **第3段階：特定戦略の追加** | 約定時フロー、決算日時、構成銘柄履歴・個別株オプション | Hu型フロー、イベント戦略、構成銘柄からのセクター指標集約 |
| **第4段階：実行・容量の精緻化** | 日中気配、参加者別フロー、借株・証拠金・インパクト情報 | ディーラー在庫推定、日中執行、運用容量・資本効率の評価 |

**最初の追加取得として最も用途が広いのは、「実契約別の日次bid/ask・OI・Greeks」と「同期現物価格・配当込みリターン」です。** Delta注文フロー用tick、全構成銘柄のオプション、参加者別在庫は、対象戦略を決めた後に追加する形で十分です。

---

**Sources:**

- [IvyDB US](https://optionmetrics.com/united-states/?utm_source=chatgpt.com)
- [# A Financial Modeling Approach to Industry Exchange-Traded Funds Selection](https://wp.lancs.ac.uk/finec2023/files/2023/01/FEC-2023-054-Illia-Kovalenko-1.pdf?utm_source=chatgpt.com#page=1)
- [The Empirical Performance of Option Implied Volatility Surface-Driven Optimal Portfolios*](https://repec.unibocconi.it/baffic/baf/papers/cbafwp22190.pdf?utm_source=chatgpt.com#page=2)
- [# Equity Volatility Term Structures and the Cross-Section of Option Returns](https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2015-Amsterdam/papers/EFMA2015_0530_fullpaper.pdf?utm_source=chatgpt.com#page=1)
- [Pricing event risk](https://www.research.ed.ac.uk/files/510014292/AlexiouEtalRF2025PricingEventRisk.pdf?utm_source=chatgpt.com#page=1)
- [OCC](https://www.theocc.com/clearance-and-settlement/clearing/etf-options?utm_source=chatgpt.com)
- [Does option trading convey stock price information?](https://www.sciencedirect.com/science/article/pii/S0304405X13003048?utm_source=chatgpt.com)
- [Option Trades](https://datashop.cboe.com/option-trades?utm_source=chatgpt.com)
- [EUR Research Information Portal](https://pure.eur.nl/files/155581748/1-s2.0-S0927539823001093-main.pdf?utm_source=chatgpt.com#page=2)
- [Journal of Banking & Finance 46 (2014) 326–342](https://repositorio.uchile.cl/bitstream/handle/2250/126570/Can-we-forecast-the-implied-volatility-surface-dynamics-of-equity-opinion-predictability-and-economic-value-test.pdf?isAllowed=y&sequence=1&utm_source=chatgpt.com#page=1)
- [XLC: State Street® Communication Services Select Sector SPDR® ETF](https://www.ssga.com/us/en/intermediary/etfs/state-street-communication-services-select-sector-spdr-etf-xlc?utm_source=chatgpt.com)
- [https://developers.lseg.com/en/api-catalog/refinitiv-data-platform/refinitiv-data-platform-apis/documentation/manuals-and-guides/ipa-volatility-surfaces/ipa-volatility-surfaces-eti](https://developers.lseg.com/en/api-catalog/refinitiv-data-platform/refinitiv-data-platform-apis/documentation/manuals-and-guides/ipa-volatility-surfaces/ipa-volatility-surfaces-eti?utm_source=chatgpt.com)



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)