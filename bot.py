import discord
from main import FusionBrainAPI
from config import API_KEY, SECRET_KEY, TOKEN


intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

client = discord.Client(intents=intents)

URL = "https://api-key.fusionbrain.ai/"
api = FusionBrainAPI(URL,API_KEY,SECRET_KEY)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')

    if message.content.startswith("/image"):
        prompt = message.content[len("/image "):].strip()
        if not prompt:
            await message.channel.send(" Bir açıklama yazmalısın! Örnek: `/image a cyberpunk robot playing guitar`")
            return
        await message.channel.send(f"Görüntü oluşturuluyor: **{prompt}** (bu işlem birkaç saniye sürebilir...)")

        try:          
            pipeline_id = api.get_pipeline()

            request_id = api.generate(prompt, pipeline_id)

            files = api.check_generation(request_id)
            if not files:
                await message.channel.send("Görsel oluşturulamadı, lütfen tekrar deneyin.")
                return
            
            output_path = "generated_image.png"
            api.save_image(files[0], output_path)

            await message.channel.send(file=discord.File(output_path))

        except Exception as e:
            await message.channel.send(f"Hata oluştu: `{e}`")

client.run(TOKEN)
