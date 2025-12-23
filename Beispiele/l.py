import sys
import logging
from sqlalchemy import create_engine


DB_SERVER_2 = "gemini-sql2"
DB_SERVER_4 = 'gemini-sql4'

logging.basicConfig(
    level= logging.INFO,
    format='%(asctime)s- %(levelname)s - %(message)s'
)

def get_connection(server,db_name,username=None,password=None):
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

def get_affiliateID(engine,affName):
    affID = None
    query= f"SELECT AFFILIATEID FROM [dbo].[AFFILIATE_1] WHERE NAME LIKE '%{affName}'"
    with engine.connect() as connection:
        result = connection.connection.execute(query)
        row = result.fetchone()
        if row:
            affID = row[0]
        else:
            logging.info("NO ELEMENTE")
    return affID


def get_data():
    country = None
    affName= None
    eng = get_connection(DB_SERVER_2,'GEMINI_PSEUDO')
    if eng:
        while country not in ['D']:
            logging.info("INSERT ONLY D FOR GERMANY")
            country= str(input()).strip().upper()
        while True:
            logging.info("INSERT THE AFFILIATENAME")
            affName= str(input()).strip()
            break    
    else:
        logging.error("Somtheing didnot work")        
    affiliate_id = get_affiliateID(eng,affName)
    if affiliate_id:
        logging.info(f"the id for the name {affName} is {affiliate_id}")
    else:
        logging.info("ERRRRRRRRRROR")    
    # logging.info(f"the id for the name {affName} is {affiliate_id}")   
    input("INSERT ANYTHING TO END THE APP") 

if __name__ == "__main__":
    get_data()