
# Installing libraries
!pip install deep-translator gradio

from deep_translator import GoogleTranslator
import gradio as gr

# main function for translatg the text
def translate_text(text, source_lang, target_lang):
    try:
        if not text.strip():
            return "please enter the text to translate"

        lang_codes = {
            'English': 'en', 'Spanish': 'es', 'French': 'fr',
            'German': 'de', 'Italian': 'it', 'Portuguese': 'pt',
            'Russian': 'ru', 'Japanese': 'ja', 'Korean': 'ko',
            'Chinese': 'zh-CN', 'Arabic': 'ar',
            'Hindi': 'hi', 'Urdu': 'ur', 'Turkish': 'tr'
        }

        source_code = lang_codes[source_lang]
        target_code = lang_codes[target_lang]

        translated = GoogleTranslator(
            source=source_code,
            target=target_code
        ).translate(text)

        return translated

    except Exception as e:
        return f"Translation error: {str(e)}"


languages = [
    'English', 'Spanish', 'French', 'German', 'Italian',
    'Portuguese', 'Russian', 'Japanese', 'Korean',
    'Chinese (Simplified)', 'Arabic', 'Hindi', 'Urdu', 'Turkish'
]

interface = gr.Interface(
    fn=translate_text,
    inputs=[
        gr.Textbox(label="Enter Text ",
                   placeholder="Type your text...", lines=5),
        gr.Dropdown(choices=languages, label="Source Language", value="English"),
        gr.Dropdown(choices=languages, label="Target Language", value="Spanish")
    ],
    outputs=gr.Textbox(label="Translated Text", lines=5),
    title="🌐 Language Translation Tool",
    allow_flagging="never",
    theme="soft",
)
interface.launch(share=True)