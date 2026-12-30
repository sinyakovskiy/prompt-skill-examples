#!/usr/bin/env python3
"""Local token counter for the prompt-shaper example (tiktoken, cl100k_base)."""
from pathlib import Path
import sys

import tiktoken

enc = tiktoken.get_encoding('cl100k_base')
for arg in sys.argv[1:]:
    p = Path(arg)
    text = p.read_text(encoding='utf-8')
    tokens = enc.encode(text, disallowed_special=())
    print(f'{p.name}: {len(tokens)} токенов · {len(text.split())} слов')
print('токенизатор: tiktoken / cl100k_base')
