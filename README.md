# Phonics Master — Tap a Letter, Hear Its Sound

A phonics practice app for kids. Words and stop sounds use your device's real text-to-speech voice
(respellings like "buh" force the phonics sound, not the letter name);
all other isolated sounds (fricatives, continuants, vowels… — TTS reads those respellings
as repeated letter names), slow blending and devices without an English
voice use live Web Audio formant synthesis. No audio files.

## Features

- **Three voices**: man / woman / child, made by changing the fundamental
  frequency and formant scale for synthesis; TTS voice selection plus
  pitch/rate for the real voice (child = female voice pitched up)
- **Lv1 Sounds**: tap any of the 26 letters to hear its phonics sound
- **Lv2 Blends**: two-letter words (at, in, on…) with slow blending playback
- **Lv3 Words**: CVC words (cat, dog, pig…) with emoji cards
- **Lv4 Words+**: digraphs and longer words (fish, cake, moon…)
- **Listening quiz**: 10 questions, hear a sound or word and pick the answer.
  Correct answers earn ⭐ stars (saved in `phonicsmaster.stars.v1`), which
  feed your PocketPet
- Japanese / English UI toggle

## How the voice works

A Klatt-style cascade formant synthesizer renders each utterance sample by
sample: an LF glottal pulse with jitter, shimmer and breath noise drives five
cascade resonators (F1–F5), formant targets glide across phoneme boundaries
(coarticulation), and stops get a closure, burst and aspiration shaped by the
following vowel. A thin room reverb and loudness normalisation finish it.

Single HTML file, no dependencies. Data stays in your browser (localStorage).
