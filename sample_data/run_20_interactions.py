import json, sys
from pathlib import Path
PROJECT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(PROJECT))
from chatbot import Chatbot
items=json.loads((Path(__file__).parent/'interaction_examples.json').read_text(encoding='utf-8'))
bot=Chatbot()
for message in items:
    print(f'USER: {message}')
    print(f'BOT:  {bot.respond(message)}')
    print()
print(f'Executed {len(items)} distinct sample inputs; history entries: {len(bot.history)}')
