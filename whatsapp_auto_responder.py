from whatsapp_chatbot_python import GreenAPIBot, Notification

id_instance = "YOUR_INSTANCE_ID"
api_token = "YOUR_API_TOKEN"
import whatsapp_chatbot_python.bot as lib_bot
lib_bot.Bot._delete_notifications_at_startup = lambda self: None


bot = GreenAPIBot(id_instance, api_token)
@bot.router.message()
def automatic_responder(notification: Notification):

    sender_id = notification.sender
    
    reply_message = "أهلاً وسهلاً، أنا لا أستخدم واتس اب حالياً. عندما أستخدمه سوف أقوم بالرد عليك مباشرةً."
    
    bot.api.sending.sendMessage(sender_id, reply_message)
    
    print(f"🎉 تم الرد تلقائياً على الحساب: {sender_id}")

bot.run_forever()
