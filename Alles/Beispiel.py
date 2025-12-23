import logging
import os
import sys
from sqlalchemy import create_engine, text
import subprocess
import datetime
import pandas as pd 
logging.basicConfig(
    level= logging.INFO,
    format='%(asctime)s- %(levelname)s - %(message)s'
)

DB_SERVER_2 = 'gemini-sql2'
DB_SERVER_4 = 'gemini-sql4'

DE_DATABASE= 'GEMINI_PSEUDO'
AU_DATABASE= 'GEMINI_PSEUDO_AT'
SW_DATABASE= 'GEMINI_PSEUDO_CH'

def get_connection (server, db_name, username=None, password=None):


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

def get_user_inputs():

    land = None
    auftrag = None
    affid = None
    updatetype= None

    while land not in ['D','A','C']:
        logging.info("Bitte entweder D oder A oder C eingeben")
        land = str(input()).upper()
    
    logging.info("AUFTRAGNUMMER EINGEBEN!")
    auftrag = str(input()).strip()
    

    affid = 0 
    while affid >= 9999 or affid <= 1000:
        try:
            logging.info("BITTE DIE RICHTIGE AFFILIATE ID EINGEBEN (zwischen 1001 und 9998)")
            affid = int(input())
        except ValueError:
            logging.error("Ungültige Eingabe. Bitte eine Zahl eingeben.")
            affid = 0 

    while updatetype not in ['V','I']:
       logging.info("ENTWEDER V ODER I")
       updatetype = str(input()).upper()

    return land, auftrag, affid, updatetype

def fetch_all_det (land_code, affiliate_id):
    
    if land_code=='D':
        database_name = DE_DATABASE
    elif land_code == 'A':
        database_name = AU_DATABASE
    elif land_code=='C':
        database_name = SW_DATABASE 
    else:
        logging.error("Keine richtige Eingabe für Land.")
        sys.exit(1) 
           

    verbindung = get_connection(DB_SERVER_2, database_name)
    logging.info(f"Verbindung zu Server 2 ({DB_SERVER_2}) wurde hergestellt.")    
    query =f"SELECT NAME FROM [dbo].[AFFILIATE_1] WHERE AFFILIATEID ={affiliate_id}"
    affiliate_name = None
    with verbindung.connect() as connection:
        res = connection.connection.execute(query).fetchone()
        if res:
            affiliate_name = res[0]
        #    logging.info(f"AFFILIATE NAME IST: {affiliate_name}")
            input("Drück eine beliebige Taste um das Programm zu beenden")    
        else: 
             logging.error("Affiliate ID auf Server 2 nicht gefunden.")
             input("Drück eine beliebige Taste um das Programm zu beenden")    
             sys.exit(1)

    verbindung2 = get_connection(DB_SERVER_4, 'ASUP')
    quey = f"SELECT FILES, FORMAT, TRENNZEICHEN FROM [dbo].[JOBS_DETAILS] WHERE AFFILIATEID ={affiliate_id} AND LAND ='{land_code}'"
    logging.info(f"Verbindung zu Server 4 ({DB_SERVER_4}) wurde hergestellt.")    
    job_details = None
    with verbindung2.connect() as connection:
        res2 = connection.connection.execute(quey).fetchone()
        if res2:
           job_details = {"files": res2[0], "format": res2[1], "delimiter": res2[2]}
        #    logging.info(f"Details von Server 4: {job_details}")
        else: 
             logging.error("Job Details auf Server 4 nicht gefunden.")
             sys.exit(1)
             
    return affiliate_name, job_details



def create_config(affid, land, updatetype, auftrag):


    now = datetime.datetime.now()
    datum_str = now.strftime("%Y%m%d")
    time_str = now.strftime("%H%M")
    vid =f"{affid}_{datum_str}_{time_str}"
     
    username = os.environ.get('USERNAME', 'Unbekannt') 
    
    config = f"{affid};{vid};{land};{updatetype};{username};{auftrag}"
    try:
        with open("Config.txt",'w') as f:
            f.write(config)
            logging.info(f"config.txt erstellt. VID: {vid}")
            return vid
    except IOError as e :
        logging.error(f"Error beim Schreiben der config.txt Datei: {e}")
        sys.exit(1)
def confirm_start():

    while True:
        logging.info("\nIst dies korrekt und soll die Verarbeitung starten? (j/n):")
        wahl1 = str(input()).lower().strip()
        
        if wahl1 == 'j':
            return True
        elif wahl1 == 'n':
            logging.info("Verarbeitung abgebrochen.")
            sys.exit(0) 
        else:
            logging.warning("Ungültige Antwort, bitte nur mit j oder n antworten.")

def run_command (command, description):
    logging.info(f"Starting from Shell {description}")
    try:
        res = subprocess.run(command,check=True,shell=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        logging.info(f"Befehl {description}")
        return res.stdout
    except subprocess.CalledProcessError as e:
        logging.error(f"FEHELER BEI AUSFÜHRUNG {description}: {e.stderr}")
        sys.exit(1)

def run_pip(landCode,vid):
    conn_string=f"Driver={{ODBC Driver 17 for SQL Server}}; Server={DB_SERVER_4};Database=ASUP;Trusted_Connection=yes;" 
    engine = create_engine(f"mssql+pyodbc:///?odbc_connect={conn_string}")        
    with engine.connect() as connection:
            connection.connection.execute(text("exec dbo.[1_create_job]"))
            connection.connection.commit()
            logging.info("Ausgeführt")




    querry_error = f"SELECT FEHLER, COUNT(DISTINCT KDNR) AS TOTALLY_FEHLER from [dbo].[W_KD] where IS NOT NULL GROUP BY FEHLER"
    querry_totall = f"SELECT COUNT(*) AS TOTALLY FROM [dbo].[W_KD]"
    df_error_kd = pd.read_sql(querry_error,engine)
    total_kd = pd.read_sql(querry_totall,engine).iloc[0]['total']

    if querry_totall >0:
        error_count = df_error_kd['anzahl'].sum()
        error_prozent= (error_count/total_kd)*100
if __name__ == '__main__':

    land, auftrag, affid, updatetype = get_user_inputs()
    

    affiliate_name, job_details = fetch_all_det(land, affid)
    
    logging.info("\n--- Zusammenfassung der Daten ---")
    logging.info(f"Affiliate Name: {affiliate_name}")
    logging.info(f"Dateien: {job_details['files']}")
    logging.info(f"Format: {job_details['format']}")
    logging.info(f"Trennzeichen: {job_details['delimiter']}")

    confirm_start()
    
    
    
    vid = create_config(affid, land, updatetype, auftrag)
    
 
