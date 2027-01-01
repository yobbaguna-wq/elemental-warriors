D=/home/claude/v126/npm/package/public/sounds/opengameart;O=/home/claude/v126/uji/a/snd
# putaran tanpa sambungan: ekor ditumpuk ke awal
lp(){ L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/$1.mp3);E=$(python3 -c "print($L-1.5)"); ffmpeg -v error -y -i $D/$1.mp3 -i $D/$1.mp3 -filter_complex "[0]atrim=1.5:$L,asetpts=PTS-STARTPTS[a];[1]atrim=0:1.5,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=1.4:c1=qsin:c2=qsin,$3" -ac 1 -ar 44100 -b:a 72k $O/cu_$2.mp3; }
lp rain-2 hujan "loudnorm=I=-20:TP=-3"; lp wind-4 angin "loudnorm=I=-22:TP=-3"; lp crickets-2 malam "loudnorm=I=-24:TP=-4"
ffmpeg -v error -y -i $D/thunder-1.mp3 -af "volume=6dB,alimiter=limit=.8,aecho=.8:.7:180|420:.3|.2" -ac 1 -ar 44100 -b:a 80k $O/cu_guntur.mp3; ls -la $O/cu_*
