import re
import argparse
from pathlib import Path

# |---- CLI definitions start ----|
parser = argparse.ArgumentParser(prog='Lrc_To_Ass', description="Convert .lrc files to .ass files")

parser.add_argument("LYRICS_PATH")

args = parser.parse_args()

lrc_file_path = args.LYRICS_PATH
lrc_file_name = Path(lrc_file_path).stem

# |---- CLI definitions end ----|

header = """[Script Info]
Title: Clean Custom Style
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding

; Main = current line
; Next = upcoming line

Style: Main,Arial,40,&H00777777,&H00FFFFFF,&H00000000,&H00000000,1,0,1,1,0,2,120,120,150,1
Style: Next,Arial,34,&H00555555,&H00FFFFFF,&H00000000,&H00000000,0,0,1,0,0,2,120,120,100,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

file_reader = open(lrc_file_path,"r")

data = file_reader.readlines()

file_reader.close()

# removing "\n" at the end of each line except last
for i in range(len(data) - 1):
  data[i] = data[i][:-1]


# maintaining a copy with only lyrics
pure_lyrics = []
for line in data:
  pure_lyric_line = re.sub(r"\[.*?\]|\<.*?\>", "", line).replace("  "," ")
  pure_lyrics.append(pure_lyric_line)

# turns into 2D matrix of row signifing line and column signifying word
pure_lyrics_matrix = []
for row in range(len(pure_lyrics)):
  pure_lyrics_line_word_list = pure_lyrics[row].split(" ")

  # cleanup just in case
  cleanup_index_list = []
  for i in range(len(pure_lyrics_line_word_list)):
    if pure_lyrics_line_word_list[i].isspace() or pure_lyrics_line_word_list[i] == "":
      cleanup_index_list.append(i)

  for i in cleanup_index_list:
    pure_lyrics_line_word_list.pop(i)

  pure_lyrics_matrix.append(pure_lyrics_line_word_list)

# getting all the line timings
line_timings = []
for line in data:
  line_timings.append(re.search(r"\[.*?\]", line).group()[1:-1])
line_timings.append('59:59:59') # for the end of last lyric


# getting all the word timings in a 2d matrix
word_timings = []
for line in data:
  line_word_timings = re.findall(r"\<.*?\>", line)
  for i in range(len(line_word_timings)):
    line_word_timings[i] = line_word_timings[i][1:-1]

  word_timings.append(line_word_timings)

# adding the time for the last word in the line for each line
for line_index in range(len(word_timings)):
  word_timings[line_index] = word_timings[line_index] + [line_timings[line_index + 1]]

# converting word timings to centiseconds
def normal_time_to_centisecond_time(normal_time):
  min_sec_centisec_list =  [int(i) for i in normal_time.replace(".",":").split(":")]

  return min_sec_centisec_list[0]*60*100 + min_sec_centisec_list[1]*100 + min_sec_centisec_list[2]

word_timings_in_centiseconds = []

for line in word_timings:
  line_timings_in_centiseconds = []

  for word_timing_index in range(len(line) - 1):
    line_timings_in_centiseconds.append(normal_time_to_centisecond_time(line[word_timing_index + 1]) - normal_time_to_centisecond_time(line[word_timing_index]))

  word_timings_in_centiseconds.append(line_timings_in_centiseconds)

# now, .ass dialogue builder
final_events_string = ""

for line_index in range(len(pure_lyrics_matrix)):
  single_event_string = "\n; ---- " + str(line_index + 1) + " ----\n"

  lyrics_line = " ".join(["{\\k" + str(word_timings_in_centiseconds[line_index][i]) + "}" + pure_lyrics_matrix[line_index][i] for i in range(len(pure_lyrics_matrix[line_index]))])

  starting_word_timing = "0:" + word_timings[line_index][0]

  ending_word_timing = "0:" + word_timings[line_index][-1]

  single_event_string += "Dialogue: 0," + starting_word_timing + "," + ending_word_timing + ",Main,,0,0,0,," + lyrics_line + "\n"

  if line_index + 1 < len(pure_lyrics_matrix):
    single_event_string += "Dialogue: 1," + starting_word_timing + "," + ending_word_timing + ",Next,,0,0,0,," + pure_lyrics[line_index + 1].upper().lstrip() + "\n"
  else:
    single_event_string += "Dialogue: 1," + starting_word_timing + "," + ending_word_timing + ",Next,,0,0,0,," + "END OF FILE"

  final_events_string += single_event_string

# finally, writing the .ass file
file_writer = open(lrc_file_name + ".ass", "w")

file_writer.write(header + final_events_string)

file_writer.close()
