from pyairtable import Api

# Configura tus credenciales
API_KEY = 'patRcbaRxzBtFEkST'
BASE_ID = 'tbl7UQCfiQXWA69vi'
TABLE_NAME = 'Pricetracker'

# Crear instancia de la API
api = Api(API_KEY)
table = api.table(BASE_ID, TABLE_NAME)

# Ejemplo: Listar todos los registros
records = table.all()
for record in records:
    print(record)