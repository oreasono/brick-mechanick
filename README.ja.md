# Brick Mechanick

**本当に動くブロックの機械を設計し、実物まで作れる。**

[brickmechanick.com](https://brickmechanick.com)

[English](README.md) · [简体中文](README.zh-CN.md) · 日本語 · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md)

Brick Mechanick は、AI エージェント用のオープンソースのスキルです。作りたい機械を言葉で伝えるか、写真を見せてください。エージェントがレゴ® テクニック互換の実在するパーツで設計し、必要なら専用の 3D プリントパーツも加え、最初から最後まで動かして衝突がないか調べ、説明書、画像、動画を作ります。設計に満足したら、[UniMake](https://studio.unimake.ai) で直接注文することも、信頼できる近くのブロック販売店を使うこともできます。ブロックも、ブロックに合う 3D プリントパーツも、設計から注文まで対応しています。

設計も検証も手元のパソコンで行います。アカウントもクラウドサービスも不要です。

![固定ギアの自転車。クランクを回すと後輪が回る](docs/fixie.webp)

*固定ギアの自転車、106 パーツ。クランクを 1 回転させると後輪が 1 回転半します。逆回転もできます。*

## 使ってみる

エージェントに次の文を送ります。

```text
https://github.com/oreasono/brick-mechanick を使って、手回しの跳ね橋を設計して。
```

**対応エージェント** &nbsp; <a href="https://claude.ai"><img src="docs/agents/claude.svg" height="22" alt=""> Claude</a> &nbsp;&nbsp;&nbsp; <a href="https://chatgpt.com"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/agents/chatgpt-dark.svg"><img src="docs/agents/chatgpt.svg" height="22" alt=""></picture> ChatGPT</a> &nbsp;&nbsp;&nbsp; <a href="https://claude.com/claude-code"><img src="docs/agents/claude-code.svg" height="22" alt=""> Claude Code</a> &nbsp;&nbsp;&nbsp; <a href="https://github.com/openai/codex"><img src="docs/agents/codex.svg" height="22" alt=""> Codex</a>

ほかにもこんな頼み方ができます。

- 固定ギアの自転車がどう動くのか教えて。
- これは私のショベルカーの写真。アームが動くバージョンを作って。
- このモデルにモーターとリモコンを付けて。
- 説明書を日本語とドイツ語で作って。
- この設計が注文できるか調べて。

## アイデアから実物まで

1. **設計**：エージェントが資料を調べ、パーツを選び、必要な 3D プリントパーツを設計して、モデルを組む
2. **チェック**：組み立て、動き、衝突を調べる
3. **電動化**（電動の設計のみ）：各部をどれだけ動かすか、どのモーターで動かせるかを割り出し、配線と制御プログラムを加えて調べる
4. **見せる**：説明書、画像、動画を作る
5. **注文**（任意）：パーツと色を 1 つずつ UniMake の工場カタログと照合し、3D プリントパーツも同じ注文に入れる。確認と支払いは UniMake で自分が行う
6. **組み立て**：本物のパーツで組み、写真を共有する

手回しの機械では、電動化の手順を飛ばします。パーツリストは標準のパーツ番号なので、ブロックはどの店でも買えます。

## すぐ使える機構ライブラリ

毎回ゼロから始める必要はありません。ライブラリには 31 の機構があり、エージェントがそのまま設計に組み込むことも、分解して作り変えることもできます。どの機構にも、編集できるモデル、動きのデータ、どこをどれだけ動かすか、固定する位置、パーツリストが付いています。

| <a href="library/flat-six-engine/README.md"><img src="library/flat-six-engine/preview.webp" width="260" alt="水平対向 6 気筒エンジン"></a><br>水平対向 6 気筒エンジン | <a href="library/pantograph/README.md"><img src="library/pantograph/preview.webp" width="260" alt="折りたたみパンタグラフ"></a><br>折りたたみパンタグラフ | <a href="library/walking-leg/README.md"><img src="library/walking-leg/preview.webp" width="260" alt="歩く脚"></a><br>歩く脚 |
|:---:|:---:|:---:|
| <a href="library/gripper/README.md"><img src="library/gripper/preview.webp" width="260" alt="2 本指グリッパー"></a><br>2 本指グリッパー | <a href="library/motor-steering/README.md"><img src="library/motor-steering/preview.webp" width="260" alt="モーター式ステアリング"></a><br>モーター式ステアリング | <a href="library/crawler-track/README.md"><img src="library/crawler-track/preview.webp" width="260" alt="履帯"></a><br>履帯 |

**[31 の機構をすべて見る（英語）](library/README.md)**

エンジンと伝動、昇降とアーム、ドアとデッキ、車輪と脚、グリッパーと作業ヘッド、ローターの 6 分類です。ライブラリは随時追加しています。

例：「この車に水平対向 6 気筒エンジンを載せて、後輪につないで」

## 設計事例

完成した機械が 2 点あります。開いて作り変えることも、機構を借りることもできます。それぞれ、チェック、電動化、注文、組み立てのどこまで進んだかを示しています。

| <a href="examples/fixie/README.md"><img src="examples/fixie/images/cover.webp" width="390" alt="固定ギアの自転車、106 パーツ、手動"></a><br>固定ギアの自転車、106 パーツ、手動 | <a href="examples/cybertruck-rc/README.md"><img src="examples/cybertruck-rc/preview.webp" width="390" alt="リモコン式サイバートラック、1,787 パーツ、モーター 3 個"></a><br>リモコン式サイバートラック、1,787 パーツ、モーター 3 個 |
|:---:|:---:|

**[設計事例を開く（英語）](examples/README.md)**

## モーターと電子部品

何を動かしたいかをエージェントに伝えると、その動きを電子部品ライブラリのモーターと照らし合わせ、使えるものと、使えない場合はその理由を示します。LEGO Powered Up などブロックに直接つながるモーターと、3D プリントのホルダーに収める CyberBrick を、購入先とともに収録しています。まずブロックで作り、ブロックではできないところだけ 3D プリントを使います。

**[モーターとハブを見る（英語）](electronics/README.md)**

頼み方の例：「グリッパーをモーターで開閉させて。」

## 入っているツール

**設計**

| ツール | できること |
|---|---|
| 実物との比較 | モデルを写真や図面と同じ角度から見比べる |
| パーツ削減 | より少ない、大きなパーツに置き換えられる場所を探す |
| 作り方の計画 | 3D プリント部品を使う版、使わない版、またはその両方を計画する |
| モーター選び | その動きができるモーターを探し、使えないものは理由を示す |
| 3D プリントパーツ | ブロックに合う専用パーツを設計し、STL ファイルに保存する |

**チェック**

| ツール | できること |
|---|---|
| 組み立てチェック | 重なり、外れたパーツ、正しく入っていないピンや軸を見つける |
| 動きのチェック | ギア、関節、リンクを可動範囲いっぱいに動かして調べる |
| 衝突チェック | 動きの各位置で、パーツどうしが食い込んでいないか調べる |
| 電気チェック | 電源、ポート、配線、入力された負荷を調べる |
| プログラムチェック | 機器に接続せずに、Pybricks のコードがハブに合うか、CyberBrick の設定とプログラムが正しいかを調べる |
| 走行チェック | リモコンの指示と、車輪や車体の動きが合っているか調べる |
| 注文チェック | パーツと色を 1 つずつ UniMake の工場カタログと照合する |

**見せる、共有する**

| ツール | 作れるもの |
|---|---|
| 説明書 | 複数の言語の組み立て説明書。ステップごとに必要なパーツを示す |
| 動画 | 個々の機構の動き、機械全体の動き、編集済みの映像 |
| 画像 | カバー画像、各方向からの図、アップ、内部が見える透視図 |
| 高画質レンダラー | Mitsuba 3 のレイトレーシングで画像と動画を作る。Mac では Metal、NVIDIA のグラフィックスカードでは CUDA、それ以外では CPU を使う |
| 動作ビューア | オフラインで開け、自分で機構を回せるページ |
| モデルとパーツリスト | 編集できる LDraw ファイル（`.mpd`）と、パーツ番号と色のリスト |

## 謝辞

**オープンソースプロジェクト**

| プロジェクト | ここでの役割 | ライセンス |
|---|---|---|
| [ldraw-nova](https://github.com/anteloc/ldraw-nova) | 組み立てを調べる | AGPL-3.0、文書は CC BY-SA 4.0 |
| [ldraw-mecha](https://github.com/anteloc/ldraw-mecha) | 機構と動きを記述する | AGPL-3.0、文書は CC BY-SA 4.0 |
| [ldraw-mujoco](https://github.com/anteloc/ldraw-mujoco) | 衝突と物理的なふるまいを調べる | AGPL-3.0 |
| [ldraw-xray](https://github.com/anteloc/ldraw-xray) | 内部の構造を見る | AGPL-3.0 |
| [MuJoCo](https://github.com/google-deepmind/mujoco) | 物理エンジン | Apache-2.0 |
| [LDraw Parts Library](https://library.ldraw.org/) | パーツの形状 | CC BY 2.0 と CC BY 4.0 |
| LDCad shadow library | パーツがつながる位置 | CC BY-SA 4.0 |
| [pybricks](https://pypi.org/project/pybricks/) と [pybricksdev](https://github.com/pybricks/pybricksdev) | ハブ用プログラムのチェックとコンパイル | MIT |
| [three.js](https://github.com/mrdoob/three.js) | 動作ビューア | MIT |
| [Playwright](https://github.com/microsoft/playwright) | ブラウザから画像と動画のフレームを取り込む | Apache-2.0 |
| [FFmpeg](https://ffmpeg.org/) | 動画のエンコード | LGPL-2.1、一部は GPL-2.0 |
| [Mitsuba 3](https://github.com/mitsuba-renderer/mitsuba3) | レイトレーシングによる画像と動画 | BSD-3-Clause |
| [LobeHub Icons](https://github.com/lobehub/lobe-icons) | エージェントのアイコン | MIT |

**商用の製品とサービス**

- [UniMake](https://studio.unimake.ai)：注文の受け付け、オンライン 3D スタジオ、工場カタログ
- [Buzee](https://buzee.io)：チーム向けのカスタムブロックキット。1 箱から注文可能
- [Claude](https://claude.ai) と [ChatGPT](https://chatgpt.com)（[Claude Code](https://claude.com/claude-code) と [Codex](https://github.com/openai/codex) を含む）：このスキルを使うエージェント
- [LEGO Powered Up](https://www.lego.com/themes/powered-up/about) と [CyberBrick](https://eu.store.bambulab.com/collections/cyberbrick)：電子部品ライブラリに入っているモーターとハブ
- [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page)：書き出したモデルを開いて編集できる

## 貢献する

いちばん役立つのは、実物を組んだときの写真と記録です。パーツのはまりの強さ、摩擦の大きさ、負荷がかかったモーターの様子がわかります。チェックでエラーになった機構や、接続位置が間違っている、または抜けているパーツの報告も助かります。うまく組めなかった例も歓迎します。

## 名前の由来

*Mechanick* は、mechanic（機械工）の古い英語のつづりです。17 世紀に Joseph Moxon が書いた職人技の手引書 *Mechanick Exercises* でも使われています。

## ライセンス

コードは [AGPL-3.0](LICENSE)、文書は [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) です。機構ライブラリと設計事例は [oreasono](https://github.com/oreasono) の作品で、同じく CC BY-SA 4.0 です。

LEGO® と TECHNIC はレゴグループの商標です。レゴグループは本プロジェクトを後援、認可、推奨していません。
