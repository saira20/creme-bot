from dotenv import load_dotenv
from pathlib import Path
import os


def get_env_var(name):
    '''Returns set env variable value'''
    load_dotenv(Path(__file__).parent / ".env")
    return os.environ[name] 
