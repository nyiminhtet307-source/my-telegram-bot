import os
from telethon import TelegramClient, events

# API ID နဲ့ HASH (ဒါတွေက မပြောင်းရဘူး)
api_id = 37423335
api_hash = 'f89c04d9b548dc280747f83bef34150a'

# Bot ကို စတင်ခြင်း
client = TelegramClient('bot', api_id, api_hash)

# ချန်နယ် ID တွေ (မင်းအတွက် အဆင်သင့်ပြင်ထားပြီးသား)
FROM_CHANNEL = -1003237264389 # စာယူမယ့် ချန်နယ်
TO_CHANNEL = -1002206649735   # စာပို့မယ့် ချန်နယ်

# စာ၊ ပုံ၊ ဗီဒီယို အကုန် Forward လုပ်မယ့် အမိန့်
@client.on(events.NewMessage(chats=FROM_CHANNEL))
async def handler(event):
    # မူရင်းချန်နယ်က message တိုင်းကို နောက်ချန်နယ်ဆီ ပို့ပေးမယ်
    await client.send_message(TO_CHANNEL, event.message)

print("Bot စတင်နေပါပြီ...")
client.start()
client.run_until_disconnected()
