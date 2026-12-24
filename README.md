# Phonics Master — Tap a Letter, Hear Its Sound

A phonics practice app for kids. Every sound and word is a **real human
recording** from [Wikimedia Commons](https://commons.wikimedia.org/),
embedded in the single HTML file — no network, no TTS, no robot voice.
Word clips are a US female voice (mostly Dvortygirl); phoneme clips are
male IPA demo recordings with the consonant cut from the first syllable.
The man / woman / child voices are pitch-shifted variants of those
recordings (formant shifted, same timing). Formant synthesis and device
TTS remain only as fallbacks.

## Features

- **Three voices**: man / woman / child, pitch-shifted from the real
  recordings
- **Lv1 Sounds**: tap any of the 26 letters to hear its phonics sound
- **Lv2 Blends**: two-letter words (at, in, on…) with slow blending playback
- **Lv3 Words**: CVC words (cat, dog, pig…) with emoji cards
- **Lv4 Words+**: digraphs and longer words (fish, cake, moon…)
- **Listening quiz**: 10 questions, hear a sound or word and pick the answer.
  Correct answers earn ⭐ stars (saved in `phonicsmaster.stars.v1`), which
  feed your PocketPet
- Japanese / English UI toggle

## Audio license / attribution

Embedded clips: Wikimedia Commons recordings by Dvortygirl, Peter Isotalo,
Denelson83 and others, mostly
[CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) (a few CC0 /
public domain). Clips were trimmed, loudness-normalised, pitch-shifted and
re-encoded; those adaptations are licensed under the same terms as each
original. Commercial use and redistribution are allowed with attribution.
Per-file sources: [audio-sources.md](audio-sources.md).
Rebuild script: [tools/build-audio.py](tools/build-audio.py).

Single HTML file, no dependencies. Data stays in your browser (localStorage).


## PWA

ブラウザのメニューから「ホーム画面に追加」すると、アプリのように起動できます。一度開けばオフラインでも使えます。記録は端末の中だけに保存されます。 アプリ内にもホーム画面追加の案内（閉じられます）と、連続日数の表示があります。
