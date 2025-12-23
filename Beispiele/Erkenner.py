import logging
import sys
from sqlalchemy import create_engine



DB_SERVER_2 = "gemini-sql2"
DB_SERVER_4='gemini-sql4'


logging.basicConfig(
    level= logging.INFO,
    format='%(asctime)s- %(levelname)s - %(message)s'
)

def get_connection(server, db_name, username=None,password=None):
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


def get_affiliateNAme(enging, affid):
    affName = None
    query = f"SELECT NAME FROM [dbo].[AFFILIATE_1] WHERE AFFILIATEID= {affid}"
    with enging.connect() as connection:
        result = connection.connection.execute(query)
        row = result.fetchone()
        if row:
            affName = row[0]
            logging.info(f"THE AFFILIATE NAME FOR THE ID {affid} is {affName}")
        else:
            logging.error("SOMETHING DIDN'T WORK ") 

    return affName

def get_affililateID(engine, affiliateName):
    affid = None
    query = f"SELECT AFFILIATEID, NAME FROM [dbo].[AFFILIATE_1] WHERE NAME LIKE '%{affiliateName}'" 
    with engine.connect() as connection:
        result = connection.connection.execute(query)
        row = result.fetchone()
        if row:
            affid = row[0]
            #logging.info(f"AFFILIATEID IS {affid}")

        else:
            logging.error("SOMETHING DIDN'T WORK ")
            input("INSERT ANYTHING TO END THE PROGRAMM")       
    return affid




def run_database_affid():
    country= None
    affi_name = None
    response = None
    affi_id= None

    engine = get_connection(DB_SERVER_2,'GEMINI_PSEUDO')
    if engine:
        while country not in ['D']:
              logging.info("PLEASE INSERT ONLY D FOR GERMANY")
              country= str(input()).strip().upper()

        while True:
            logging.info("INSERT THE AFFILIATENAME")

            try:
                  affi_name= str(input()).strip()
                  if affi_name:
                       break
                  else:
                       logging.info("TRY AGAIN")

            except Exception as e: 
                 logging.error(f"ERROR IS {e}")
        affID = get_affililateID(engine,affi_name)
        logging.info(f"THE AFFILIATEID FOR {affi_name} is {affID}")
        print('______' *30)
                    
        logging.info("DO YOU WANT TO SEE ALSO THE NAME OF THE ID")
        while response not in ['j','n']:
            logging.info("PLEASE INSERT ONLY j OR n")
            response = str(input()).strip()
            if response == 'j':
                try:
                    logging.info("INSERT ID")

                    affi_id= int(input())
                    if affi_id:
                        break
                    else:
                        logging.info("TRY AGAIN")
                except Exception as e :
                    logging.error(f"THE ERROR IS {e}")
            if response=='n':
                sys.exit(1)        

        affiliateName = get_affiliateNAme(engine,affi_id)      
        #logging.info(f"THE AFFILIATE NAME FOR {affi_id} is {affiliateName}")    
        input("INSERT ANYTHING TO END THE PROGRAMM")          





         


    else:
         logging.error("SOMETHING DIDNT WORK I'M HERE")
         input("INSERT ANYTHING TO END THE PROGRAMM")       
             


if __name__ == "__main__":
    run_database_affid()
                
