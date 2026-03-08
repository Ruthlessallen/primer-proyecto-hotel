import sqlite3


class base_datos:
    def __init__(self, bd_nombre="reservas_bd"):
        self.bd_path = bd_nombre + ".db"
        self.conectar()
        self.creacion_tabla()

    def conectar(self):
        try:
            self.conexion = sqlite3.connect(self.bd_path)
            self.cursor = self.conexion.cursor()
        except sqlite3.Error as e:
            print("Error al conectar a la base de datos de reservas.")
            print(e)

    def creacion_tabla(self):
        creacion_sql = """
        CREATE TABLE IF NOT EXISTS RESERVAS(
        id INTEGER PRIMARY KEY, 
        nombre TEXT, 
        apellido1 TEXT, 
        apellido2 TEXT, 
        checkin TEXT, 
        checkout TEXT,
        tipohab TEXT)
        """
        self.cursor.execute(creacion_sql)
        self.conexion.commit()

    def guardado(self, datos):
        sql_insert = """
        INSERT INTO RESERVAS (nombre, apellido1, apellido2, checkin, checkout, tipohab)
        VALUES (?, ?, ?, ?, ?, ?)
        """
        try:
            self.cursor.execute(sql_insert, datos)
            self.conexion.commit()
            return True
        except sqlite3.Error as e:
            print(f"No se ha podido guardar la reserva: {e}")
            return False

    def leer_reservas(self):
        sql_select = "SELECT * FROM RESERVAS"
        self.cursor.execute(sql_select)
        return self.cursor.fetchall()

    def eliminar_reserva(self, reserva_id):
        sql_delete = "DELETE FROM RESERVAS WHERE id= ?"

        try:
            self.cursor.execute(sql_delete, (reserva_id,))
            self.conexion.commit()
            print(f"Reserva {reserva_id} eliminada")
            return True
        except sqlite3.Error as e:
            print(f"No se ha podido eliminar la reserva {reserva_id}")
            return False

    def actualizar_reserva(self, datos):
        sql_update = """
        UPDATE RESERVAS SET
            nombre =?,
            apellido1=?,
            apellido2=?,
            checkin=?,
            checkout=?,
            tipohab=?
        WHERE id=?"""
        try:
            self.cursor.execute(sql_update, datos)
            self.conexion.commit()
            print(f"Reserva actualizada")
            return True
        except sqlite3.Error as e:
            print(f"Error de base de datos: {e}")
            print(f"Datos que se han pasado: {datos}")
            print(f"No se ha podido actualizar la reserva.")
            return False
