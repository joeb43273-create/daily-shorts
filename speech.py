"""Checks HOW words are pronounced. A word recognizer hears "ok-TOP-us" and still writes "octopus"; this one hears single sounds."""
import json, logging, re, subprocess, warnings
import espeakng_loader, numpy as np, torch, torchaudio
from huggingface_hub import hf_hub_download
from phonemizer.backend import EspeakBackend
from phonemizer.backend.espeak.wrapper import EspeakWrapper
from phonemizer.separator import Separator
from transformers import Wav2Vec2ForCTC, logging as tl
warnings.filterwarnings('ignore'); tl.set_verbosity_error(); tl.disable_progress_bar(); logging.getLogger('phonemizer').setLevel(logging.ERROR)
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
REPO, REV = 'facebook/wav2vec2-lv-60-espeak-cv-ft', 'ae45363bf3413b374fecd9dc8bc1df0e24c3b7f4'
VOCAB = json.load(open(hf_hub_download(REPO, 'vocab.json', revision=REV)))
# Sounds that are the same to an American ear in running speech share a group; everything else is a different sound.
SAME = ['ə ʌ ɐ', 'ɪ ᵻ i iː', 'ɑː ɔ ɔː ɑ ɒ', 'ɚ ɜː ɹ ɝ əl', 'ɑːɹ', 'oʊ əʊ o', 't ɾ d', 'æ a', 'uː ʊ u', 'ɛ e', 'z s', 'n ŋ', 'l əl', 'ɔːɹ oːɹ', 'ɪɹ iə', 'aɪɚ aɪə']
GROUP = {v: [v] for v in VOCAB}
for g in SAME:
    g = [q for q in g.split() if q in VOCAB]
    for q in g: GROUP[q] = g
GROUP['ə|ʊ'] = GROUP['ə']+['ʊ']
# Words with more than one correct American pronunciation, or that the dictionary gets wrong.
SAY = {'octopus': 'ɑː k t ə p ə|ʊ s'}  # OK-tuh-puhs or OK-tuh-pooss, never ok-TOP-us
_model = []

def expected(words):
    """Sounds of each word as a general American speaker says it."""
    words = [re.sub(r"[^\w']", '', w) for w in words]
    out = EspeakBackend('en-us').phonemize(words, separator=Separator(phone=' ', word='', syllable=''), strip=True)
    return [[p for p in SAY.get(w.lower(), o).split() if p in GROUP] for w, o in zip(words, out)]

def sounds(wav, words):
    """For each word: (how surely its weakest sound was right, 0 to 1; that sound; what was heard instead)."""
    if not _model: _model.append(Wav2Vec2ForCTC.from_pretrained(REPO, revision=REV).eval())
    a = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-']), np.float32).copy()
    with torch.inference_mode(): lp = _model[0](torch.tensor((a-a.mean())/a.std())[None]).logits[0].log_softmax(-1)
    names = {i: p for p, i in VOCAB.items()}
    ph = expected(words); flat = [p for w in ph for p in w]
    # one column per expected sound, holding the chance of any sound in its group
    kinds = sorted(set(flat)); em = torch.stack([lp[:, 0]]+[lp[:, [VOCAB[q] for q in GROUP[k]]].logsumexp(-1) for k in kinds], 1)
    path, _ = torchaudio.functional.forced_align(em[None], torch.tensor([[kinds.index(p)+1 for p in flat]]), blank=0)
    spans, out, i = torchaudio.functional.merge_tokens(path[0], em.gather(1, path[0][:, None])[:, 0]), [], 0
    for w in ph:
        r = []
        for p, s in zip(w, spans[i:i+len(w)]):
            seg = lp[s.start:s.end]; best = seg.max(0).values.clone(); best[0] = -99
            r.append((float(em[s.start:s.end, kinds.index(p)+1].max().exp()), p, names[int(best.argmax())]))
        out.append(min(r) if r else (1., '', '')); i += len(w)
    return out

def foreign(a, sr, _m=[]):
    """Highest chance, over 3 second stretches, that the speaker sounds British, Australian or Indian rather than North American."""
    import librosa
    from transformers import pipeline
    if not _m: _m.append(pipeline('audio-classification', model='dima806/english_accents_classification'))
    a, n = librosa.resample(a, orig_sr=sr, target_sr=16000), 48000
    return max(sum(r['score'] for r in _m[0]({'raw': a[i:i+n], 'sampling_rate': 16000}, top_k=None) if r['label'] not in ('us', 'canada'))
               for i in sorted({*range(0, max(1, len(a)-n), 16000), max(0, len(a)-n)}))
