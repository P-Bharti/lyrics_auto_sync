# LYRICS AUTO SYNC
Lyrics Auto Sync is a fork of [mikezzb](https://github.com/mikezzb)'s project [lyrics-sync](https://github.com/mikezzb/lyrics-sync), which is licensed under Apache 2.0 License viewable [here](lyrics-sync/LICENSE).

Lyrics Auto Sync automatically syncs the given audio to the given (english/romanised) lyrics, and outputs a .ass file (optionally a .lrc file, the stripped vocals of the audio and the csv of the start and end of each word too), stored in the "final_output" folder created on the initial bootup

This fork is a simple CLI implementation of the original project, that also converts the default .lrc files to the more asthetic .ass files.

The newly added files are:
1. lrc_to_ass/lrc_to_ass_converter.py
2. lyrics-sync/auto_syncer_script.py
3. main.py
4. README.md

(environment.yml is copied from inside lyrics-sync for better user experience)

## USAGE
For the inital bootup,
```conda env update -f environment.yml```

From then on,
```python main.py FULL_AUDIO_PATH FULL_LYRICS_PATH [-lrc to preserve interim lrc files] [-voc to preserve interim stripped vocal files] [-words to preserve csv of start end of each word]```

To change the final destination of any resultant file (.ass/.lrc/.wav [vocal]/.csv [words]), edit [main.py](main.py)'s variables (final_xxxx_path) visible at the top of the script