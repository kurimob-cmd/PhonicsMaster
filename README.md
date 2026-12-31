# Phonics Master — Tap a Letter, Hear Its Sound

A phonics practice app for kids. Every sound and word is a **real human
recording at its natural pitch — no pitch conversion**, embedded in the
single HTML file. No network, no robot voice.

- **Woman**: words by a US female voice (mostly Dvortygirl, Wikimedia
  Commons); phonemes by VCTK speaker p228 via
  [oyekamal/phonics-sounds](https://huggingface.co/datasets/oyekamal/phonics-sounds)
  (CC BY 4.0), except /r/, which reuses the man's clip.
- **Man**: words by Grendelkhan (CC0) and other Lingua Libre speakers;
  phonemes from male IPA demo recordings (Peter Isotalo, Denelson83 et
  al.) with the consonant cut from the first syllable. "ox" reuses the
  woman's clip (no male recording found).

The old child voice was pitch-shifted and was removed on 2026-12-26.
Formant synthesis and device TTS (natural pitch) remain only as fallbacks
if a clip fails to decode.

## Features

- **Two real voices**: woman / man, both unconverted recordings
- **Lv1 Sounds**: tap any of the 26 letters to hear its phonics sound
- **Lv2 Blends**: two-letter words (at, in, on…) with slow blending playback
- **Lv3 Words**: CVC words (cat, dog, pig…) with emoji cards
- **Lv4 Words+**: digraphs and longer words (fish, cake, moon…)
- **Listening quiz**: 10 questions, hear a sound or word and pick the answer.
  Correct answers earn ⭐ stars (saved in `phonicsmaster.stars.v1`), which
  feed your PocketPet
- Japanese / English UI toggle

## Audio license / attribution

Embedded clips: Wikimedia Commons / Lingua Libre recordings by Dvortygirl,
Grendelkhan, Vealhurl, Wodencafe, SHUBHAM KR SONI, Peter Isotalo,
Denelson83 and others (mostly
[CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), some CC0 /
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) / public domain),
plus VCTK speaker p228 phonemes via oyekamal/phonics-sounds (CC BY 4.0;
CSTR VCTK Corpus, University of Edinburgh, DOI 10.7488/ds/2645).
Clips were trimmed, loudness-normalised and re-encoded — **never
pitch-shifted**; those adaptations are licensed under the same terms as
each original. Commercial use and redistribution are allowed with
attribution.
Per-file sources: [audio-sources.md](audio-sources.md).
Rebuild script: [tools/build-audio.py](tools/build-audio.py).

Single HTML file, no dependencies. Data stays in your browser (localStorage).


## PWA

ブラウザのメニューから「ホーム画面に追加」すると、アプリのように起動できます。一度開けばオフラインでも使えます。記録は端末の中だけに保存されます。 アプリ内にもホーム画面追加の案内（閉じられます）と、連続日数の表示があります。
- When a new version is available, an update notice appears at the bottom of the page. Tap "Update" to switch to the latest version.
