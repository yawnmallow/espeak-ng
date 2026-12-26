"""usage: join.py <old dir> <new dir> <out.wav>  (each word: old, new)"""
import pathlib, sys, wave
old, new, out = sys.argv[1:]
data = []; par = None
for a in sorted(pathlib.Path(old).glob('*.wav')):
    for d, gap in ((old, .35), (new, 1.1)):
        with wave.open(str(pathlib.Path(d) / a.name)) as f:
            par = f.getparams(); data.append(f.readframes(par.nframes))
        data.append(b'\0\0' * int(par.framerate * gap))
with wave.open(out, 'wb') as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(par.framerate); f.writeframes(b''.join(data))
print(round(sum(map(len, data)) / 2 / par.framerate, 1), 's')
