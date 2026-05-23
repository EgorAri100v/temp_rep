import tomllib

with open("config/settings.toml", "rb") as f:
    config = tomllib.load(f)

VK_TOKEN = config["bot"]["vk_token"]
#TELEGRAM_TOKEN = config["bot"]["telegram_token"]
VK_WEBHOOK_URL = config["webhook"]["vk_url"]
#TELEGRAM_WEBHOOK_URL = config["webhook"]["telegram_url"]
