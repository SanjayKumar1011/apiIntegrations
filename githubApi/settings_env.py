from dotenv import load_dotenv
import os
load_dotenv()

GITHUB_PAT = os.getenv("GITHUB_PAT")
GITHUB_USERNAME = os.getenv("GITHUB_USERNAME")
BASE_URL = "https://api.github.com"