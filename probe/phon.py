"""usage: phon.py <libespeak-ng.so> <data dir> <word list> <out.tsv>"""
import ctypes, sys
lib = ctypes.CDLL(sys.argv[1])
lib.espeak_TextToPhonemes.restype = ctypes.c_char_p
assert lib.espeak_Initialize(1, 0, sys.argv[2].encode(), 0) > 0
assert lib.espeak_SetVoiceByName(b'de') == 0
def phon(word):
    buf = ctypes.create_string_buffer(word.encode('utf-8'))
    ptr = ctypes.c_void_p(ctypes.addressof(buf)); out = []
    while ptr.value:
        r = lib.espeak_TextToPhonemes(ctypes.byref(ptr), 1, 0)
        if r: out.append(r.decode('utf-8', 'replace').strip())
    return ' '.join(out)
words = open(sys.argv[3], encoding='utf-8').read().split()
with open(sys.argv[4], 'w', encoding='utf-8') as f:
    for w in words: f.write(f'{w}\t{phon(w)}\n')
print(len(words), 'words')
