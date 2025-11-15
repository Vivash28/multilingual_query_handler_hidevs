Multilingual Support - Translate to English
A minimal Python console application that translates incoming customer queries from any language into English, using the free Googletrans library.

Features
Translate customer messages from any language to English, instantly.

Simple command-line interface.

No API keys or paid services required.

Runs anywhere you can run Python, including VS Code with default Python setup.

Installation
Clone or download this project.

Install the required Python package:

text
pip install googletrans==4.0.0-rc1
Usage
Run the program:

text
python translate_app.py
Enter any query or phrase in any language at the prompt.

Press Enter.

The English translation will be displayed.

Type exit to quit.

Example
text
Enter your query (or type 'exit' to quit):
Bonjour, comment allez-vous?
Translated: Hello, how are you?
Try other phrases:

¿Dónde está la estación de tren?﻿ → Translated: Where is the train station?

Wie spät ist es?﻿ → Translated: What time is it?

你好，早上好﻿ → Translated: Hello, good morning

Code
All code is in translate_app.py. No configuration or API keys needed.

Notes
Googletrans sometimes uses unofficial Google Translate APIs, which might be less stable for very heavy use or automation.

For best results, run in a new virtual environment if you use other Python packages (to avoid dependency conflicts).