import sys
import logging
from sqlalchemy import create_engine


DB_SERVER_2 = 'gemini-sql2'
DB_SERVER_4 ='gemini-sql4'

logging.basicConfig(
    level= logging.INFO,
    format= '%(asctime)s- %(levelname)s - %(message)s'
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


def get_AffiliateName(e,affID):
    affName= None
    query = f"SELECT NAME FROM [dbo].[AFFILIATE_1] WHERE AFFILIATEID = {affID}"

    with e.connect() as connection:
        res = connection.connection.execute(query)
        row = res.fetchone()
        if row:
            affName= row[0]

        else:
            logging.info("Check the Connection") 
    return affName
def get_AffiliatID(e,affNAME):
    affID= None
    query = f"SELECT AFFILIATEID FROM [dbo].[AFFILIATE_1] WHERE NAME LIKE '%{affNAME}'"

    with e.connect() as connection:
        res = connection.connection.execute(query)
        row = res.fetchone()
        if row:
            affID= row[0]

        else:
            logging.info("Check the Connection") 
    return affID

def get_run():
    country = None
    affId=None
    affName=None
    respn= None

    engine = get_connection(DB_SERVER_2,'GEMINI_PSEUDO')
    if engine:
        while country not in ['D']:
            logging.info('PlEASE INSERT ONLY D FOR GERMANY')
            country = str(input()).strip().upper()
        while True:
            logging.info("INSERT THE AFFILIATE ID")
            try:
                
                affId= int(input())
            except  Exception as e :
                logging.error(f"TRY AGAIN {e}")
            break
   
        affName= get_AffiliateName(engine,affId)
        logging.info(f"The Name of the id {affId} is {affName}")
        logging.info("DO YOU WANT TO KNOW THE ID TOO ")
        while respn not in ['j','n']:
            logging.info("please insert y for yes and n for no")
            respn= str(input()).strip()
        while True:
            if respn == 'j':
                affId = get_AffiliatID(engine,affName)
                logging.info(f"THE ID FOR THE NAME {affName} is {affId}")    
                break
            else:
                sys.exit(1)

    input("INSERT ANYTHING TO END THE PROGRAMM")        



if __name__ == '__main__':
    get_run()