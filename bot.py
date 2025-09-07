from telegram import (
    Update,
    ReplyKeyboardMarkup,
    KeyboardButton,
)
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# Replace these with your actual info
BOT_TOKEN = '7103708025:AAExPBUrVuEkVr8aNDvJs_ESzEkfRjvmnXI'
OWNER_USER_ID = 7007077756  # Replace with your Telegram user ID
OWNER_USERNAME = '@itzmesimba'

# Start command handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [KeyboardButton("Submit Task")],
        [KeyboardButton("Query")]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(
        "Welcome to Main Menu 🏠",
        reply_markup=reply_markup
    )

# Handle text messages
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "Submit Task":
        await update.message.reply_text("Send proof with number.")
    elif text == "Query":
        await update.message.reply_text(f"Contact owner: {OWNER_USERNAME}")
    else:
        await update.message.reply_text("Please choose an option from the menu.")

# Handle images with caption (proof submission)
async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.caption:
        # Forward the image to the owner
        await update.message.forward(chat_id=7007077756)

        # Notify the user
        await update.message.reply_text(
            "Proof under verification. You will only receive a reward if your proof is valid."
        )
    else:
        await update.message.reply_text(
            "Please send the image with a caption containing the number."
        )

# Main function to run the bot
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO & filters.Caption(), handle_photo))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
