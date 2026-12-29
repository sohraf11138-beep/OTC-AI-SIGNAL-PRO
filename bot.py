import os
import logging

import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes


logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
)
logger = logging.getLogger("quotax_signal_bot")

BINANCE_KLINES_URL = "https://api.binance.com/api/v3/klines"
DEFAULT_SYMBOLS = ("BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT")


def ema(values, period):
    if not values:
        return []
    multiplier = 2 / (period + 1)
    result = [float(values[0])]
    for value in values[1:]:
        result.append((float(value) - result[-1]) * multiplier + result[-1])
    return result


def rsi(values, period=14):
    if len(values) < period + 1:
        return None

    gains = []
    losses = []
    for previous, current in zip(values, values[1:]):
        change = current - previous
        gains.append(max(change, 0))
        losses.append(max(-change, 0))

    average_gain = sum(gains[:period]) / period
    average_loss = sum(losses[:period]) / period

    for gain, loss in zip(gains[period:], losses[period:]):
        average_gain = (average_gain * (period - 1) + gain) / period
        average_loss = (average_loss * (period - 1) + loss) / period

    if average_loss == 0:
        return 100.0
    return 100 - (100 / (1 + average_gain / average_loss))


def fetch_klines(symbol, interval="1m", limit=100):
    response = requests.get(
        BINANCE_KLINES_URL,
        params={"symbol": symbol.upper(), "interval": interval, "limit": limit},
        timeout=10,
    )
    response.raise_for_status()
    candles = response.json()
    if not candles:
        raise ValueError("No market candles returned")
    return candles


def analyze_symbol(symbol):
    candles = fetch_klines(symbol)
    closes = [float(candle[4]) for candle in candles]
    ema9 = ema(closes, 9)
    ema21 = ema(closes, 21)
    rsi14 = rsi(closes)

    if rsi14 is None:
        raise ValueError("Not enough candles for RSI")

    fast = ema9[-1]
    slow = ema21[-1]
    price = closes[-1]

    if fast > slow and rsi14 < 70:
        direction = "UP"
    elif fast < slow and rsi14 > 30:
        direction = "DOWN"
    else:
        direction = "WAIT"

    return {
        "symbol": symbol.upper(),
        "price": price,
        "ema9": fast,
        "ema21": slow,
        "rsi14": rsi14,
        "direction": direction,
    }


def format_signal(result):
    direction = result["direction"]
    icon = {"UP": "🟢", "DOWN": "🔴", "WAIT": "🟡"}[direction]
    return (
        f"{icon} <b>{result['symbol']}</b>\n"
        f"Price: <code>{result['price']:.4f}</code>\n"
        f"EMA 9/21: <code>{result['ema9']:.4f}</code> / "
        f"<code>{result['ema21']:.4f}</code>\n"
        f"RSI 14: <code>{result['rsi14']:.1f}</code>\n"
        f"Direction: <b>{direction}</b>\n"
        f"Source: Binance 1-minute public data\n"
        "Educational analysis only — not a guarantee or investment advice."
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "OTC AI Signal Bot\n\n"
        "Commands:\n"
        "/signal SYMBOL — analyze one Binance symbol\n"
        "/scan — scan default 1-minute symbols\n"
        "/help — show usage\n\n"
        "Example: /signal BTCUSDT\n\n"
        "This bot does not execute trades."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)


async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.effective_message.reply_text(
            "Use: /signal BTCUSDT"
        )
        return

    symbol = context.args[0].upper()
    try:
        result = analyze_symbol(symbol)
        await update.effective_message.reply_text(
            format_signal(result),
            parse_mode="HTML",
        )
    except requests.RequestException as error:
        logger.warning("Market data request failed for %s: %s", symbol, error)
        await update.effective_message.reply_text(
            f"Could not retrieve market data for {symbol}. Please try again."
        )
    except (ValueError, KeyError) as error:
        logger.warning("Invalid symbol or analysis for %s: %s", symbol, error)
        await update.effective_message.reply_text(
            f"Could not analyze {symbol}. Check the Binance symbol."
        )


async def scan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "Scanning 1-minute Binance markets..."
    )
    messages = []
    for symbol in DEFAULT_SYMBOLS:
        try:
            messages.append(format_signal(analyze_symbol(symbol)))
        except (requests.RequestException, ValueError, KeyError) as error:
            logger.warning("Scan failed for %s: %s", symbol, error)

    if not messages:
        await update.effective_message.reply_text(
            "No market data is available right now."
        )
        return

    await update.effective_message.reply_text(
        "\n\n".join(messages),
        parse_mode="HTML",
    )


def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is required")

    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("signal", signal))
    application.add_handler(CommandHandler("scan", scan))
    application.run_polling(
        allowed_updates=Update.ALL_TYPES,
        drop_pending_updates=True,
    )


if __name__ == "__main__":
    main()
