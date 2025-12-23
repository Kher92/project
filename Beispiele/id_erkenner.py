import sys
import os 
import logging
from sqlalchemy import create_engine


DB_SERVER_2  ="gemini-sql2"
DB_SERVER_4  ="gemini-sql4"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s- %(levelname)s - %(message)s'
)


def get_connection (server,db_name, username=None, password=None):
    try:
        if username and password:
            conn_string = f"Driver={{ODBC Driver 17 for SQL Server}}; Server={server};Database={db_name};UID={username};pwd={password}"
        else:
            conn_string=f"Driver={{ODBC Driver 17 for SQL Server}}; Server={server};Database={db_name};Trusted_Connection=yes;" 
        engine = create_engine(f"mssql+pyodbc:///?odbc_connect={conn_string}")        
        with engine.connect() as connection:
            logging.info(f"Verbindung zu {server}/{db_name} erfolgt")
            return engine
    except Exception as e:
        logging.error(f"Datenbankverbindung zu {server}/{db_name} fehlgeschlagen")
        logging.error(f"Fehlermeldung {e}")
        sys.exit(1)

def get_affiliate_name (engine,affiliate_name):
    affi_id = None
    query = f"SELECT AFFILIATEID FROM [dbo].[AFFILIATE_1] WHERE NAME like '%{affiliate_name}'"
    with engine.connect() as connection:
        result = connection.connection.execute(query)
        row = result.fetchone()
    if row:
            affi_id = row[0]
            logging.info(f"THE ID OF THE {affiliate_name}  IS {affi_id}")
    else:
        logging.info(f"ES GIBT KEINE Name FÜR {affiliate_name}")        
    return affi_id



def run_connection():
    country = None
    affi_name = None
    enginge2 = get_connection(DB_SERVER_2,db_name='GEMINI_PSEUDO')
    if enginge2:
        logging.info(f"ZUGRIFF AUF DEN SERVER {DB_SERVER_2} erfolgt")
        while country not in ['D']:
            logging.info("BITTE NUR D FÜR DEUTSCHLAND EINGEBEN")
            country= input().upper()
        while True:
            logging.info('affiliateName eingebe')
            try:

                affi_name= str(input()).strip()
                if affi_name:
                    break
                else:
                    logging.info("BITTE NUR NAMEN EINGEBEN UND KEINE ZAHLEN")
            except ValueError:
                 logging.warning("ungültige")
        logging.info(f"LAND: D, AFFILIATEID:{affi_name}")
        affiliate_id = get_affiliate_name(enginge2,affi_name)
        if affiliate_id:
            logging.info(f"affiliate ID: {affiliate_id}")
        else:
             logging.info("TRACK")
        input("Drück eine beliebige Taste um das Programm zu beenden")     
    else:
         logging.error("KEINE VERBIDNUNG")             
         input("Drück eine beliebige Taste um das Programm zu beenden")         


if __name__ == "__main__":
    run_connection()