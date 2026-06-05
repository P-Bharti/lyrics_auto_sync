from lsync import LyricsSync
import argparse


parser = argparse.ArgumentParser(prog='Auto_Syncer_Script',
                                 description="Auto Sync Audio to English/Romanised Lyrics; Generating .lrc, isolated vocals, and word timings")

parser.add_argument("AUDIO_PATH")
parser.add_argument("LYRICS_PATH")

args = parser.parse_args()

audio_path = args.AUDIO_PATH
lyrics_path = args.LYRICS_PATH

lsync = LyricsSync()
words, lrc = lsync.sync(audio_path, lyrics_path)
