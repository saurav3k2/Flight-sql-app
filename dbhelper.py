import mysql.connector
import self


class DB:
    def __init__(self):
        ## Connect the database
        try:
            self.conn = mysql.connector.connect(
                host='127.0.0.1',
                user='root',
                password='root123',
                database='flights'
            )

            self.mycursor = self.conn.cursor()

            print("Connection established")

        except Exception as e:
            print("Error:", e)

    def fetch_city_name(self):
        city = []
        self.mycursor.execute("""
         select distinct(destination) from flights
         union 
         select distinct(source) from flights
         """)
        data = self.mycursor.fetchall()

        for item in data:
            city.append(item[0])
        return city

    def fetch_all_flights(self, source , destination):
        self.mycursor.execute("""    
        select Airline , Route, Dep_Time , Duration , Price from flights
        where Source = '{}' and Destination = '{}'
        """.format(source, destination))
        data = self.mycursor.fetchall()
        return data   

    def fetch_airline_frequency(self):
        airline = []
        frequency = []
        self.mycursor.execute("""
        select Airline , count(*) from flights
        group by Airline
        """)
        data= self.mycursor.fetchall()

        for item in data:
            airline.append(item[0])
            frequency.append(item[1])
        return airline , frequency

    def busy_airport(self):
        city = []
        frequency = []
        self.mycursor.execute("""SELECT source, COUNT(*) 
                              FROM (
                              SELECT source FROM flights
                              UNION ALL
                              SELECT destination AS source FROM flights) t
                              GROUP BY source
                              ORDER BY COUNT(*) DESC;
        """)

        data = self.mycursor.fetchall()

        for item in data:
            city.append(item[0])
            frequency.append(item[1])
        return city  , frequency


    def daily_frequency(self):
        date = []
        frequency = []
        self.mycursor.execute("""select Date_of_Journey ,
                                        count(*) from flights
                                 group by Date_of_Journey
        """)

        data = self.mycursor.fetchall()

        for item in data:
            date.append(item[0])
            frequency.append(item[1])
        return date  , frequency
