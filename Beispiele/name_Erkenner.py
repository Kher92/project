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


def connect_to_the_server(server,db_name,username=None,password=None):
    logging.info("CONNECT TO THE SERVER")
    try:
        if username and password:
            conn_string = f"Driver={{ODBC Driver 17 for SQL Server}}; Server={server};Database={db_name};UID={username};pwd={password}"
        else:
            conn_string=f"Driver={{ODBC Driver 17 for SQL Server}}; Server={server};Database={db_name};Trusted_Connection=yes;" 

        engine = create_engine(f"mssql+pyodbc:///?odbc_connect={conn_string}")

        with engine.connect() as connection :
                  logging.info(f"Verbindung zu {server}/{db_name} erfolgt")
        return engine
    except Exception as e:
        logging.error(f"Datenbankverbindung zu {server}/{db_name} fehlgeschlagen")
        logging.error(f"Fehlermeldung {e}")
        sys.exit(1)
   
        


def get_affiliate(engine,affid):
    affi_name = None
    query = f"SELECT NAME FROM [dbo].[AFFILIATE_1] WHERE AFFILIATEID= {affid}"
    with engine.connect() as connection:
        result = connection.connection.execute(query)
        row = result.fetchone()
    if row:
            affi_name = row[0]
            logging.info(f"THE NAME OF THE ID  IS {affi_name}")
    else:
        logging.info(f"ES GIBT KEINE ID FÜR {affid}")        
    return affi_name     






def from_database():
    country = None
    affid = None
    enginge2 = connect_to_the_server(DB_SERVER_2,db_name='GEMINI_PSEUDO')
    if enginge2:
        logging.info(f"ZUGRIFF AUF DEN SERVER {DB_SERVER_2} erfolgt")
        while country not in ['D']:
            logging.info("BITTE NUR D FÜR DEUTSCHLAND EINGEBEN")
            country= input().upper()
        while True:
            logging.info('affiliateid eingebe')
            try:

                affid= int(input())
                if 1000<=affid<=9999:
                    break
                else:
                     logging.warning("BITTE NUR EINE ZAHL ZWISCHEN 1000 UND 9999 EINGEBEN")
            except ValueError:
                 logging.warning("ungültige")
        logging.info(f"LAND: D, AFFILIATEID:{affid}")
        affiliate_name = get_affiliate(enginge2,affid)
        if affiliate_name:
            logging.info(f"affiliate Name: {affiliate_name}")
        else:
             logging.info("TRACK")
        input("Drück eine beliebige Taste um das Programm zu beenden")     
    else:
         logging.error("KEINE VERBIDNUNG")             
         input("Drück eine beliebige Taste um das Programm zu beenden")     

if __name__ == "__main__":
     from_database()