import sqlite3


class cardex:
    def __init__(self, bd_nombre_c="cardex"):
        self.bd_path = bd_nombre_c + ".db"
        self.conectar()
        self.creacion_cardex()

    def conectar(self):
        try:
            self.conexion = sqlite3.connect(self.bd_path)
            self.cursor = self.conexion.cursor()
        except sqlite3.Error as e:
            print("Error, no se ha podido conectar con la base de datos de cardex")
            print(e)

    def creacion_cardex(self):
        creacion_sql_c = """
        CREATE TABLE IF NOT EXISTS PERFIL(
        id INTEGER PRIMARY KEY,
        nombre TEXT,
        apellido1 TEXT, 
        apellido2 TEXT,
        nacimiento TEXT,
        dni TEXT UNIQUE, 
        ciudad TEXT,
        cp TEXT,
        telefono TEXT, 
        email TEXT)
        """
        try:
            self.cursor.execute(creacion_sql_c)
            self.conexion.commit()
            return True
        except sqlite3.Error as e:
            print("No se ha podido crear la tabla")
            print(e)
            return False

    def guardado_c(self, datos_c):
        sql_insert = """
        INSERT INTO PERFIL(nombre, apellido1, apellido2, nacimiento, dni, ciudad, cp, telefono, email)
        VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        try:
            self.cursor.execute(sql_insert, datos_c)
            self.conexion.commit()
            return True
        except sqlite3.Error as e:
            print(f"No se ha podido guardar el perifl")
            print(e)
            return False

    def leer_cardex(self):
        sql_select = "SELECT * FROM PERFIL"
        self.cursor.execute(sql_select)
        return self.cursor.fetchall()

    def eliminar_cardex(self, cardex_id):
        sql_delete = "DELETE FROM PERFIL WHERE id=?"

        try:
            self.cursor.execute(sql_delete, (cardex_id,))
            self.conexion.commit()
            print(f"Se ha eliminado el perfil número {cardex_id}")
            return True
        except sqlite3.Error as e:
            print("No se ha podido eliminar la reserva")
            print(e)
            return False

    def actualizar_cardex(self, datos_c):
        sql_update = """
UPDATE PERFIL SET 
        nombre =?,
        apellido1 =?,
        apellido2 =?,
        nacimiento=?,
        dni =?,
        ciudad =?,
        cp =?,
        telefono =?,
        email =?
        WHERE id=?"""
        try:
            self.cursor.execute(sql_update, datos_c)
            self.conexion.commit()
            print("Perfil actualizado")
        except sqlite3.Error as e:
            print(f"Error de base de datos de cardex: {e}")
            print(f"Datos que se han pasado: {datos_c}")
            print(f"No se ha podido actualizar el cardex.")
            return False
