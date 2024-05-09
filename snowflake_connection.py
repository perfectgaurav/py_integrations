import snowflake.connector


# Establishing connection

conn = snowflake.connector.connect(
    user='sanyamgupta',
    password='Avadhesh@1887',
    account='gjhpiev-ie49023',
    warehouse='COMPUTE_WH',
    database='adventureworks'
    )

# Creating cursor
cursor = conn.cursor()

# Query to extract data
query = 'SELECT * FROM PERSON.ADDRESSTYPE;'

# Executing the query
cursor.execute(query)

# Fetching data
data = cursor.fetchall()
print(type(data))
print(data)


# Closing cursor and connection
cursor.close()
conn.close()
