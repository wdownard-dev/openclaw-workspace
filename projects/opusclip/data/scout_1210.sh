#!/bin/bash
Y=~/tools/ytdlp-venv/bin/yt-dlp
F=/home/williamdownard/openclaw-sites/bin/ffmpeg
S=~/.openclaw/workspace/projects/opusclip/screens/scout
mkdir -p "$S"
while read -r name id fps; do
  mkdir -p ~/dl/$name
  $Y -q --ffmpeg-location /home/williamdownard/openclaw-sites/bin -f 'bv*[height<=480]+ba/b[height<=480]' --merge-output-format mp4 -o "$HOME/dl/$name/src.%(ext)s" "https://youtu.be/$id" 2>&1 | tail -2
  $Y --skip-download --print '%(upload_date)s %(uploader)s | %(duration)s' "https://youtu.be/$id"
  $F -v error -y -i ~/dl/$name/src.mp4 -vf "fps=$fps,scale=180:-1,tile=8x6" -frames:v 1 "$S/${name}_1210.png"
done <<L
portland_ppb PFM4ZxySaqY 1/25
hood_fox4 -H0CbsjkUls 1/5
L
ls $S | grep 1210
