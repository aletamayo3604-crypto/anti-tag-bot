import os, random, pytz, asyncio, logging, signal
import datetime as dt
from telegram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler

# --- Config ---
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID   = os.getenv("CHAT_ID")  # e.g., -1001234567890  (string ok)
TZ_NAME   = os.getenv("TZ", "America/New_York")
ANNOUNCE  = os.getenv("ANNOUNCE", "1")  # "1" to announce the randomized minute

# --- Validation ---
if not BOT_TOKEN or not CHAT_ID:
    raise SystemExit("Missing BOT_TOKEN or CHAT_ID in environment")

TZ = pytz.timezone(TZ_NAME)
bot = Bot(BOT_TOKEN)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

async def send_go():
    now = dt.datetime.now(TZ)
    base = now.replace(hour=7, minute=0, second=0, microsecond=0)
    if now > base:
        base += dt.timedelta(days=1)

    # Random minute within [0, 19] and second within [0, 59]
    m = random.randint(0, 19)
    s = random.randint(0, 59)
    fire_time = base.replace(minute=m, second=s)

    if ANNOUNCE == "1":
        try:
            await bot.send_message(chat_id=CHAT_ID,
                text=f"⏳ Ventana 07:00–07:20.\nHoy el GO saldrá en **{m:02d}:{s:02d}** dentro del rango.")
        except Exception as e:
            logging.error(f"Announce failed: {e}")

    delay = (fire_time - dt.datetime.now(TZ)).total_seconds()
    if delay > 0:
        await asyncio.sleep(delay)

    try:
        await bot.send_message(chat_id=CHAT_ID, text="🟢 GO — TAG ahora")
        logging.info("GO sent")
    except Exception as e:
        logging.error(f"GO send failed: {e}")

async def scheduler_task():
    sched = AsyncIOScheduler(timezone=TZ)
    # Schedule job daily at 06:59:50 to compute random time and sleep until GO
    sched.add_job(send_go, 'cron', hour=6, minute=59, second=50)
    sched.start()
    logging.info("Scheduler started")
    # Keep process alive
    while True:
        await asyncio.sleep(3600)

def main():
    loop = asyncio.get_event_loop()

    # Graceful shutdown
    stop = asyncio.Event()
    def shutdown(*_):
        stop.set()
    for sig in (signal.SIGINT, signal.SIGTERM):
        try:
            loop.add_signal_handler(sig, shutdown)
        except NotImplementedError:
            pass

    async def runner():
        t = asyncio.create_task(scheduler_task())
        await stop.wait()
        t.cancel()
        with contextlib.suppress(asyncio.CancelledError):
            await t

    try:
        loop.run_until_complete(runner())
    finally:
        loop.close()

if __name__ == "__main__":
    import contextlib
    main()
