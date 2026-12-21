"""Text-to-speech app in your own cloned voice. Opens in the browser on this computer only (127.0.0.1).
python app.py   -> tab 1 "बोलो": paste a script, pick voice + style, get the audio
                   tab 2 "नई आवाज़": upload a long recording, it picks the cleanest 10 s and saves a new voice"""
import os, sys, glob, time, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gradio as gr
from engine import Engine, STYLES
from dub import dub

BANK = os.path.abspath(os.path.join(HERE, '..', '..', 'voice_bank', 'clone'))
OUTS = os.path.join(os.path.expanduser('~'), 'reel_voice', 'outputs')
_E = None


def voices():
    return sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(BANK, '*', 'ref.wav'))) or ['(koi awaaz nahi)']


def engine():
    global _E
    if _E is None: _E = Engine(os.environ.get('CLONE_ENGINE', 'auto'))
    return _E


def speak(text, voice, style, seed):
    if not text.strip(): raise gr.Error('Pehle script likho.')
    if not os.path.exists(os.path.join(BANK, voice, 'ref.wav')): raise gr.Error('Pehle "नई आवाज़" tab mein awaaz banao.')
    out = os.path.join(OUTS, time.strftime('%Y%m%d_%H%M%S')); os.makedirs(out, exist_ok=True)
    src = os.path.join(out, 'script.txt'); open(src, 'w', encoding='utf-8').write(text)
    out, rep = dub(src, voice=voice, style=style, seed=int(seed), out=out, E=engine())
    msg = f"{rep['duration_s']:.1f} s awaaz, {rep['minutes_taken']} min. "
    if rep.get('similarity_mean') is not None:
        msg += f"Awaaz kitni milti hai (0-1): average {rep['similarity_mean']}, sabse kam {rep['similarity_min']}. "
        low = [l['n'] for l in rep['lines'] if l['similarity'] is not None and l['similarity'] < 0.75]
        if low: msg += f"Line {low} kam mili: seed badal kar dobara banao."
    if rep['engine'] != 'chatterbox': msg += ' DHYAN: ye clone nahi, test awaaz hai (Chatterbox load nahi hua).'
    st = os.path.join(out, 'dub_studio.wav')
    return st, [st, os.path.join(out, 'dub.wav')], msg + f"\nFolder: {out}"


def new_voice(audio, name):
    name = ''.join(c for c in (name or '').strip().lower() if c.isalnum() or c in '_-')
    if not audio or not name: raise gr.Error('Audio file aur ek naam (English letters) dono chahiye.')
    r = subprocess.run([sys.executable, os.path.join(HERE, 'prep_ref.py'), audio, name, '--out', os.path.dirname(BANK)],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode: raise gr.Error(r.stderr[-500:] or r.stdout[-500:])
    return os.path.join(BANK, name, 'refs_preview.wav'), r.stdout, gr.update(choices=voices(), value=name)


EXAMPLE = ('[josh] क्या आपने कभी सोचा है, कागज़ का जहाज़ ज़मीन में क्यों घुस जाता है?\n'
           'इसका जवाब हवा में छिपा है। जब जहाज़ आगे बढ़ता है, तो हवा उसे ऊपर धकेलती है।\n\n'
           '[drama] और फिर, सब कुछ बदल गया!')

with gr.Blocks(title='Meri Awaaz TTS') as demo:
    gr.Markdown('## मेरी आवाज़: स्क्रिप्ट लिखो, उसी आवाज़ में सुनो\n'
                'हर लाइन अलग बोली जाएगी। खाली लाइन = लंबा ठहराव। लाइन के शुरू में [shant] [normal] [josh] [drama] लिख सकते हैं। '
                'नंबर शब्दों में लिखो (३०० नहीं, "तीन सौ")।')
    with gr.Tab('बोलो'):
        txt = gr.Textbox(label='स्क्रिप्ट', lines=10, value=EXAMPLE)
        with gr.Row():
            v = gr.Dropdown(voices(), value=voices()[0], label='आवाज़')
            s = gr.Radio(list(STYLES), value='normal', label='अंदाज़')
            sd = gr.Number(value=7, precision=0, label='seed (बदलो तो नई रीडिंग)')
        b = gr.Button('आवाज़ बनाओ', variant='primary')
        au = gr.Audio(label='स्टूडियो आवाज़ (EQ के साथ)', type='filepath')
        fl = gr.File(label='डाउनलोड', file_count='multiple')
        info = gr.Textbox(label='जाँच', lines=3)
        b.click(speak, [txt, v, s, sd], [au, fl, info])
    with gr.Tab('नई आवाज़'):
        gr.Markdown('लंबी रिकॉर्डिंग डालो (m4a, mp3, wav)। सबसे साफ़ 10 सेकंड अपने-आप चुने जाएँगे। '
                    'अच्छे नतीजे के लिए: बिना म्यूज़िक, एक ही आदमी, जैसे बोलना है वैसे जोश में।')
        a = gr.Audio(label='रिकॉर्डिंग', type='filepath')
        n = gr.Textbox(label='आवाज़ का नाम (English, जैसे vishal_josh)')
        b2 = gr.Button('आवाज़ बनाओ')
        pv = gr.Audio(label='चुने गए 3 हिस्से (पहला = मुख्य)', type='filepath')
        rp = gr.Textbox(label='रिपोर्ट', lines=4)
        b2.click(new_voice, [a, n], [pv, rp, v])

if __name__ == '__main__':
    demo.launch(server_name='127.0.0.1', inbrowser=True)
