import os, asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
from telethon.tl.functions.help import GetNearestDcRequest

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
SESSION = os.environ.get("SESSION")
CHANNEL = os.environ.get("CHANNEL", "channel_username")

client = TelegramClient(StringSession(SESSION) if SESSION else "auto_answer_session", API_ID, API_HASH)

async def main():
    await client.start()
    print("Your account DC:", client.session.dc_id)

    nd = await client(GetNearestDcRequest())
    print("Nearest DC to this server:", nd.nearest_dc, "| server country:", nd.country)

    ch = await client.get_entity(CHANNEL)
    if getattr(ch, "photo", None) and hasattr(ch.photo, "dc_id"):
        print("Channel DC:", ch.photo.dc_id)
    else:
        print("Channel has no photo, DC unknown")

    await client.disconnect()

asyncio.run(main())
