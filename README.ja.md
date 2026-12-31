# フォニックスマスター — もじをタップすると おとが なるよ

子ども向けフォニックス練習アプリ。単音も単語もすべて
**本物の人間の録音そのまま（ピッチ変換なし）**で、単一HTMLファイルに
埋め込んであります。ネット不要、ロボ声なし。

- **おかあさん**: 単語はアメリカ女性の声（大半が Dvortygirl、
  Wikimedia Commons）、単音は VCTK 話者 p228（oyekamal/phonics-sounds、
  CC BY 4.0）。/r/ だけ男性クリップを共用。
- **おとうさん**: 単語は Grendelkhan（CC0）ほか Lingua Libre 話者、
  単音は男性のIPAデモ録音（Peter Isotalo、Denelson83 ほか）から
  子音部分を切り出したもの。"ox" だけ女性クリップを共用
  （男性録音が見つからなかったため）。

以前の「こども」声はピッチ変換だったため、2026-12-26に廃止しました。
フォルマント合成と端末TTS（自然なピッチ）は、クリップが再生できない
場合のフォールバックとして残しています。

## 機能

- **声2種切替**: おかあさん／おとうさん（どちらも無変換の実録音）
- **Lv1 おと**: アルファベット26文字をタップして単音を聞く
- **Lv2 2もじ**: at, in, on などをゆっくりつなげて読むブレンディング
- **Lv3 ことば**: cat, dog, pig など3文字単語＋絵文字カード
- **Lv4 ことば+**: fish, cake, moon など二重字・少し長い単語
- **ききとりクイズ**: 10問。音や単語を聞いて答えを選ぶ。正解数分の
  ⭐スターが貯まり（`phonicsmaster.stars.v1` に保存）、ポケットペットの
  ごはんに使えます
- 日本語／英語切替

## 音声のライセンス・出典

埋め込み音声は Wikimedia Commons / Lingua Libre の録音（Dvortygirl、
Grendelkhan、Vealhurl、Wodencafe、SHUBHAM KR SONI、Peter Isotalo、
Denelson83 ほか。大半が
[CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)、
一部 CC0 / [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) /
パブリックドメイン）と、VCTK 話者 p228 の単音
（oyekamal/phonics-sounds、CC BY 4.0。CSTR VCTK Corpus、
エディンバラ大学、DOI 10.7488/ds/2645）です。
切り出し・音量正規化・再エンコードのみで、**ピッチ変換はしていません**。
改変版も原素材と同じ条件で提供され、出典表示のうえ商用利用・再配布が
可能です。
ファイルごとの出典: [audio-sources.md](audio-sources.md)。
再生成スクリプト: [tools/build-audio.py](tools/build-audio.py)。

単一HTMLファイル、外部依存なし。データは端末の中だけ（localStorage）。
- 新しいバージョンが出たら、ページ下部に更新通知が表示されます。「更新する」を押すと最新版に切り替わります。
