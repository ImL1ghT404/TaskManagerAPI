from dotenv import load_dotenv
import os

load_dotenv()

# Database
DATABASE_URL=os.getenv("DATABASE_URL")

# Time exp token (seconds)
# ACCESS_EXP_TIME=15 
# REFRESH_EXP_TIME=60*60*24*7 # 7 days
ACCESS_EXP_TIME=15 
REFRESH_EXP_TIME=60*60*24*7 # 7 days


# Secret keys
ACCESS_SECRET_KEY=os.getenv("access_secret_key")
REFRESH_SECRET_KEY=os.getenv("refresh_secret_key")