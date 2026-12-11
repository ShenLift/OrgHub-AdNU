import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    SECRET_KEY = os.getenv("SECRET_KEY") or "dev-secret-key"

    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL") or (
        f"mysql+pymysql://"
        f"{os.getenv('MYSQL_USER')}:"
        f"{os.getenv('MYSQL_PASSWORD')}@"
        f"{os.getenv('MYSQL_HOST')}:"
        f"{os.getenv('MYSQL_PORT')}/"
        f"{os.getenv('MYSQL_DB')}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    MYSQL_HOST = os.getenv("MYSQL_HOST", "")
    
    if "aivencloud" in MYSQL_HOST:
        SQLALCHEMY_ENGINE_OPTIONS = {
            "connect_args": {
                "ssl": {
                    "ca": os.path.join(os.path.dirname(__file__), "ca.pem")
                }
            }
        }

# import os
# from dotenv import load_dotenv

# load_dotenv()

# class Config:
#     SECRET_KEY = os.getenv("SECRET_KEY")

#     SQLALCHEMY_DATABASE_URI = (
#         f"mysql+pymysql://"
#         f"{os.getenv('MYSQL_USER')}:"
#         f"{os.getenv('MYSQL_PASSWORD')}@"
#         f"{os.getenv('MYSQL_HOST')}:"
#         f"{os.getenv('MYSQL_PORT')}/"
#         f"{os.getenv('MYSQL_DB')}"
#     )

#     SQLALCHEMY_TRACK_MODIFICATIONS = False