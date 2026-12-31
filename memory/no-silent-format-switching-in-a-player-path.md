---
name: no-silent-format-switching-in-a-player-path
description: No player path switches the audio format by itself: Playback quality decides, the troubleshooter offers another level.
scope: [server]
strength: must
source: attested
added: 2026-12-31
---
A player path does not change the audio format by itself when a stream fails or a link is slow. The Playback quality setting decides what a player is sent, and the troubleshooter is where a user is offered another level. Each level stands for its kind of audio: Lossless, uncompressed is PCM, Lossless, compressed is a lossless codec (FLAC, ALAC over AirPlay) and High quality, compressed is a lossy codec (MP3, AAC or Opus, by protocol).

**Why:** a silent switch shows nowhere in the settings, can end in a heavier stream than the user chose and stays until a restart. The troubleshooter makes the same change with the user's knowledge.
