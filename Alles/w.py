# '''/* 
# in der Automatisierung wird nach dem Land gefragt und dananch nach dem Auftragsnummer, nachdem man 
# dies eingegeben hat, sollte man die AffiliateID eingeben, damit die Automatisierung zugeordnet wird.
# Für die Eingabe Deutschland werden  erst die Daten aus dem Sql2 hervorgehoben und dann den Namen
# von der AffiliateID abgefragt. 



# */'''
# import sys
# import logging
# import os
# from sqlalchemy import create_engine
# sys.path.append(os.path.join(os.path.dirname(__file__),'..'))
# import datetime
# from Beispiele.Beispiel import get_connection
# # ,get_user_inputs,create_config,confirm_start,fetch_all_det


# logging.basicConfig(
#     level= logging.INFO,
#     format='%(asctime)s- %(levelname)s - %(message)s'
# )

# DB_SERVER_2 = 'gemini-sql2'
# DB_SERVER_4 = 'gemini-sql4'

# DE_DATABASE= 'GEMINI_PSEUDO'
# AU_DATABASE= 'GEMINI_PSEUDO_AT'
# SW_DATABASE= 'GEMINI_PSEUDO_CH'
# DATABASE_4 = 'ASUP'

# def get_user_inputs():
#     land = None
#     affid = 0
#     updatetype= None
#     auftragsnummer= None


#     while land not in ['D','A','C']:
#         logging.info("D für Deutschland A für Österrisch C für die Schweiz")
#         land = str(input()).strip().upper()
#         if land:
#             logging.info("Der Datenbank wird aufgerufen")
#         else:
#             logging.info("Bitte nur D,A,C eingeben")

#     while affid <=1000 or affid >= 9999:
#         logging.info("Gib die AffililateID")
#         affid= int(input())
#     while updatetype not in ['j','n']:
#         logging.info("J für Update n für abbrecheb")
#         updatetype= str(input()).strip()
#     logging.info("Auftragsnummer eingeben")
#     auftragsnummer=str(input()).strip()

#     return land,affid,updatetype,auftragsnummer

# def fetch_all(landCode,aff):
#     database= None
#     if landCode=='D':
#         database = DE_DATABASE
#     elif landCode=='A':
#         database = AU_DATABASE
#     elif landCode=='C':
#         database = SW_DATABASE
#     else:
#         sys.exit(1)

#     ver = get_connection(DB_SERVER_2,database)
#     query= f"Select Name from [dbo].[AFFILIATE_1] where AFFILIATEID ={aff}"
#     with ver.connect() as connection:
#         res = connection.connection.execute(query).fetchone()
#         aff_name = res[0]

#     ver2 = get_connection(DB_SERVER_4,DATABASE_4)
#     query2= f"Select FILES,FORMAT,TRENNZEICHEN from [dbo].[JOBS_DETAILS] where AFFILIATEID ={aff} and land ='{landCode}'"
#     with ver2.connect() as connection:
#         res1 = connection.connection.execute(query2).fetchone()
#         files = res1[0]  + " " , res1[1] + " ", res1[2] 
#         logging.info(f"Files {res1[0]}\n format {res1[1]}\n Trennzeichen {res1[2]} ")


#     return aff_name, files            

# def create_conifg(affid,vid,land,updatetype,auftrag):
#     now = datetime.datetime.now()
#     datum_str = now.strftime("%Y%m%d")
#     time_str = now.strftime("%H%M")
#     vid = {affid}_{datum_str}_{time_str}
#     username = os.environ.get('USERNAME','UNKOWN')
#     config = f"{affid};{vid};{land};{updatetype};{username};{auftrag}"
#     try:
#         with open('Config.txt') as f:
#             f.write(config)
#     # now = datetime.datetime.now()
#     # datum_str = now.strftime("%Y%m%d")
#     # time_str = now.strftime("%H%M")
#     # vid =f"{affid}_{datum_str}_{time_str}"
     
#     # username = os.environ.get('USERNAME', 'Unbekannt') 
    
#     # config = f"{affid};{vid};{land};{updatetype};{username};{auftrag}"
#     # try:
#     #     with open("Config.txt",'w') as f:
#     #         f.write(config)
#     #         logging.info(f"config.txt erstellt. VID: {vid}")
#     #         return vid
#     # except IOError as e :
#     #     logging.error(f"Error beim Schreiben der config.txt Datei: {e}")
#     #     sys.exit(1)
        
# def confirm_start():

#     while True:
#         logging.info("\nIst dies korrekt und soll die Verarbeitung starten? (j/n):")
#         wahl1 = str(input()).lower().strip()
        
#         if wahl1 == 'j':
#             return True
#         elif wahl1 == 'n':
#             logging.info("Verarbeitung abgebrochen.")
#             sys.exit(0) 
#         else:
#             logging.warning("Ungültige Antwort, bitte nur mit j oder n antworten.")



# if __name__== "__main__":
#     land, affid, updatetype, auftragsnummer = get_user_inputs()
#     fetch_all(land, affid)
 