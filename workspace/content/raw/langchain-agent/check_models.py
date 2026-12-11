from anthropic import Anthropic
import os
from dotenv import load_dotenv

load_dotenv()

# Create a .env file with this code:

# Anthropic API Configuration
# ANTHROPIC_API_KEY=""



# Get your Anthropic API key at https://console.anthropic.com/settings/keys and save it as ANTHROPIC_API_KEY in your .env file.

client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

for model in client.models.list():
    print(model.id)