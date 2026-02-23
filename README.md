# 🌐 Language Translation Tool
### 🏢 CodeAlpha Internship Task | Developed by Khoula

---

## 📌 About the Project

The Language Translation Tool is a web application developed during my internship at **CodeAlpha**. It enables users to translate text between **14 major world languages** instantly using **Google Translate**, wrapped in a clean and simple Gradio interface.

---

## 🚀 Features

- 🌍 Supports 14 major world languages
- ⚡ Real-time translation via Google Translate API
- 🖱️ Simple dropdowns for source & target language selection
- 🛡️ Graceful error handling for empty inputs & API failures
- 📝 Multi-line text boxes for longer passages
- 🎨 Soft Gradio theme for a polished look
- 🌐 Public URL sharing via `share=True`

---

## 🌍 Supported Languages

| Language | Code | Language | Code |
|----------|------|----------|------|
| English | `en` | Russian | `ru` |
| Spanish | `es` | Japanese | `ja` |
| French | `fr` | Korean | `ko` |
| German | `de` | Chinese (Simplified) | `zh-CN` |
| Italian | `it` | Arabic | `ar` |
| Portuguese | `pt` | Hindi | `hi` |
| Turkish | `tr` | Urdu | `ur` |

---

## 🛠️ Tech Stack

| Technology | Role |
|------------|------|
| Python | Core programming language |
| deep-translator | GoogleTranslator class for Google Translate API |
| Gradio | Web interface — text boxes, dropdowns, form layout |

---

## ⚙️ How It Works

1. User types or pastes text into the input box
2. User selects the **source language** from the dropdown
3. User selects the **target language** from the dropdown
4. `translate_text()` maps language names → ISO codes
5. `GoogleTranslator` sends the text to Google Translate API
6. Translated text is displayed instantly in the output box
7. Errors and empty inputs are caught and shown as readable messages

---

## 📦 Installation & Setup

**1. Install Dependencies**
```bash
pip install deep-translator gradio
```

**2. Run the Application**
```bash
python translation_tool.py
```

**3. Use the Interface**  
Enter your text, pick source and target languages, and hit **Submit**.  
Use `share=True` to generate a public shareable link.

---

## 🔧 Code Highlights

**Language Code Mapping**  
A dictionary maps user-friendly names to ISO codes for the API:
```python
lang_codes = {'English': 'en', 'Urdu': 'ur', 'Arabic': 'ar', ...}
```

**Error Handling**  
All translation calls are wrapped in `try/except` — the app never crashes unexpectedly.

**Gradio Interface**  
Built with `gr.Interface` (form layout), ideal for single-input/output tasks. Flagging is disabled for a cleaner UX.

---

## 🙋‍♀️ Author

**Khoula**  
Intern @ CodeAlpha  
📅 February 2026
