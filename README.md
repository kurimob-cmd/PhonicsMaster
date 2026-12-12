# Phonics Master — Tap a Letter, Hear Its Sound

A phonics practice app for kids. Every sound is synthesized live in the browser
with Web Audio formant synthesis — no audio files, no text-to-speech.

## Features

- **Three voices**: man / woman / child, made by changing the fundamental
  frequency (105 / 198 / 300 Hz) and formant scale (vocal-tract length)
- **Lv1 Sounds**: tap any of the 26 letters to hear its phonics sound
- **Lv2 Blends**: two-letter words (at, in, on…) with slow blending playback
- **Lv3 Words**: CVC words (cat, dog, pig…) with emoji cards
- **Lv4 Words+**: digraphs and longer words (fish, cake, moon…)
- **Listening quiz**: 10 questions, hear a sound or word and pick the answer;
  stars (⭐) are saved to `phonicsmaster.stars.v1` and feed PocketPet
- Japanese / English UI toggle

## How the voice works

A sawtooth glottal source runs through a bank of three band-pass filters set
to the vowel's formants (F1/F2/F3). Consonants are built from filtered noise
(fricatives, stop bursts), low murmurs (nasals, voicing) and formant glides
(liquids, w/y). Diphthongs glide the formants between two vowel targets.

Single HTML file, no dependencies. Data stays in your browser (localStorage).
