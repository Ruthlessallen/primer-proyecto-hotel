import tkinter as tk
import sqlite3
from tkinter import ttk
from tkcalendar import DateEntry
import datetime
from PIL import Image, ImageTk
import os
from base_datos import base_datos
from cardex import cardex


class Hotel:
    def __init__(self):
        self.root = tk.Tk()  # Para crear la ventana
        self.combobox_hab = tk.StringVar()
        self.root.title("CRM-Hotel")  # Para darle titulo a la ventana
        self.root.geometry("800x600")  # dimensiones de la ventana
        self.root.resizable(True, True)  # redimensionable en x e y
        self.root.minsize(800, 600)  # tamaño minimo
        self.root.state("zoomed")  # ajusta a la pantalla
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_columnconfigure(2, weight=1)
        self.root.grid_columnconfigure(3, weight=1)
        self.root.grid_rowconfigure(0, weight=1)
        # da titulo dentro de la ventana
        self.titulo_app = tk.Label(self.root, text="CRM-Hotel")
        # self.titulo_app.pack() #verifica que el widget es visible#
        # para fijar donde irá titulo_app en la ventana: fila, columna, ocupacion entre columnas, y margen
        self.titulo_app.grid(row=1, column=1, columnspan=2, pady=0)

        # os
        base_dir = os.path.dirname(os.path.abspath(__file__))
        ruta_icono_rvas = os.path.join(base_dir, "icons", "rvas.png")
        ruta_icono_cardex = os.path.join(base_dir, "icons", "cardex.png")

        # imagenes convertidas a pil:
        img_rvas = Image.open(ruta_icono_rvas).resize((32, 32))
        self.icon_rvas = ImageTk.PhotoImage(img_rvas)
        img_cardex = Image.open(ruta_icono_cardex).resize((32, 32))
        self.icon_cardex = ImageTk.PhotoImage(img_cardex)

        # frame de visualizacion
        self.PRINCIPAL = tk.Frame(self.root)
        self.PRINCIPAL.grid(row=0, column=0, columnspan=10, sticky="nsew")
        self.root.grid_rowconfigure(0, weight=1)

        # frame donde van iconos
        self.nav = tk.Frame(self.root, bg="lightblue")
        self.nav.grid(row=1, column=0, columnspan=10, sticky="nsew")
        self.nav.grid_columnconfigure(2, weight=1)

        self.reserva_id_editar = None
        self.cardex_id_editar = None

        """
        ICONOS
        """
        # icono de reservas
        self.btn_rvas = tk.Button(
            self.nav, image=self.icon_rvas, command=self.toggle_rvas
        )
        self.btn_rvas.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        # icono cardex
        self.btn_cardex = tk.Button(
            self.nav, image=self.icon_cardex, command=self.toggle_cardex
        )
        self.btn_cardex.grid(row=0, column=2, padx=5, pady=5, sticky="e")

        """
        BASE DE DATOS
        """

        # base de datos
        self.gestor_bd = base_datos("reservas_bd")
        # creamos la tabla de datos: treeview-frame
        self.frame_bd = tk.Frame(self.PRINCIPAL)
        columnas = (
            "ID",
            "NOMBRE",
            "PRIMER APELLIDO",
            "SEGUNDO APELLIDO",
            "CHECK-IN",
            "CHECK-OUT",
            "TIPO DE HABITACION",
        )
        self.tabla_reservas = ttk.Treeview(
            self.frame_bd, columns=columnas, show="headings"
        )
        self.tabla_reservas.grid(
            row=0,
            column=2,
            columnspan=10,
        )
        for c in columnas:
            self.tabla_reservas.heading(c, text=c)
            self.tabla_reservas.column(c, width=120, anchor=tk.CENTER)
        self.tabla_reservas.column("ID", width=50, anchor=tk.CENTER)
        self.frame_bd.grid_columnconfigure(0, weight=1)
        self.frame_bd.grid_columnconfigure(1, weight=1)
        self.frame_bd.grid_columnconfigure(3, weight=1)
        self.frame_bd_visible = False

        # base de datos CARDEX
        self.gestor_cardex = cardex("cardex")
        # tabla de cardex
        self.frame_cardex = tk.Frame(self.PRINCIPAL)
        columnas_cardex = (
            "ID",
            "NOMBRE",
            "PRIMER APELLIDO",
            "SEGUNDO APELLIDO",
            "FECHA DE NACIMIENTO",
            "DNI",
            "CIUDAD",
            "CODIGO POSTAL",
            "TELEFONO",
            "EMAIL",
        )
        self.tabla_cardex = ttk.Treeview(
            self.frame_cardex, columns=columnas_cardex, show="headings"
        )
        self.tabla_cardex.grid(row=0, column=2, columnspan=10)
        for p in columnas_cardex:
            self.tabla_cardex.heading(p, text=p)
            self.tabla_cardex.column(p, width=95, anchor=tk.CENTER)
        self.tabla_cardex.column("ID", width=50, anchor=tk.CENTER)
        self.frame_cardex.grid_columnconfigure(0, weight=1)
        self.frame_cardex_visible = False
        """
        BASE DE DATOS 
        """

        # creamos un frame donde irá el formulario
        self.formulario = tk.Frame(self.frame_bd)
        self.formulario.grid(row=0, column=15, padx=20, pady=20, sticky="ne")

        # creamos un frame donde iran los botones de la tabla de datos
        self.botones_rvas = tk.Frame(self.frame_bd)
        self.botones_rvas.grid(row=0, column=0, pady=5, sticky="nw")
        self.botones_rvas.grid_columnconfigure(0, weight=0)

        # creamos el frame del form_cardex
        self.form_cardex = tk.Frame(self.frame_cardex)
        self.form_cardex.grid(row=0, column=15, pady=5, padx=5, sticky="e")

        # creamos el frame de los botones del cardex
        self.botones_cardex = tk.Frame(self.frame_cardex)
        self.botones_cardex.grid(row=0, column=0, pady=5, padx=5, sticky="nw")

        """
        BOTONES
        """
        # botones para reservas:
        # boton de crear reserva
        self.btn_guardar_reserva = tk.Button(
            self.botones_rvas,
            text="Crear reserva",
            width=20,
            command=self.crear_reserva,
        )
        self.btn_guardar_reserva.grid(row=1, column=1, pady=5, sticky="e")
        self.estado = tk.Label(self.root, text="", fg="blue")
        self.estado.grid(row=20, column=0, columnspan=20, pady=5)

        # boton limpiar formulario
        self.btn_limpiar = tk.Button(
            self.formulario, text="Borrar", width=25, command=self.limpiar
        )
        self.btn_limpiar.grid(row=8, column=2, pady=5)
        # boton guardar formulario
        self.btn_guardar_rva = tk.Button(
            self.formulario, text="Guardar", width=25, command=self.crear_reserva
        )
        self.btn_guardar_rva.grid(row=8, column=1, pady=5)
        self.mostrar_reservas()

        # boton de eliminar reserva
        self.btn_eliminar_reserva = tk.Button(
            self.botones_rvas,
            text="Eliminar reserva",
            width=20,
            command=self.eliminar_reserva_click,
        )
        self.btn_eliminar_reserva.grid(row=3, column=1, pady=5, sticky="w")
        self.estado_borrar = tk.Label(self.root, text="", fg="red")
        self.estado_borrar.grid(row=0, column=1, pady=5)

        # botones para cardex:
        # boton nuevo cardex
        self.btn_nuevo_cardex = tk.Button(
            self.botones_cardex, text="Nuevo", width=25, command=self.crear_cardex
        )
        self.btn_nuevo_cardex.grid(row=1, column=0, pady=5, sticky="w")

        # boton eliminar cardex
        self.btn_eliminar_cardex = tk.Button(
            self.botones_cardex, text="Eliminar", width=25, command=self.eliminar_cardex
        )

        self.btn_eliminar_cardex.grid(row=3, column=0, pady=5, sticky="w")

        # boton crear cardex dentro de form_cardex
        self.btn_crear_perfil = tk.Button(
            self.form_cardex, text="Crear perfil", width=20, command=self.crear_cardex
        )

        self.btn_crear_perfil.grid(row=13, column=2, sticky="s")

        # limpiar form cardex
        self.btn_limpiar_form_cardex = tk.Button(
            self.form_cardex, text="Borrar", width=15, command=self.limpiar_fcardex
        )
        self.btn_limpiar_form_cardex.grid(row=13, column=1, sticky="w")

        # bind para editar reservas
        self.tabla_reservas.bind("<Double-1>", self.editar_reserva)

        # bind para editar cardex
        self.tabla_cardex.bind("<Double-1>", self.editar_cardex)

        """
        FORMULARIO DE RESERVA
        """

        # nombre
        self.Nombre = tk.Label(self.formulario, text="Nombre: ")
        self.Nombre_in = tk.Entry(self.formulario, width=20)
        self.Nombre.grid(row=2, column=1, pady=5, sticky="e")
        self.Nombre_in.grid(row=2, column=2, pady=5)

        # apellidos
        self.Apellido1 = tk.Label(self.formulario, text="Primer apellido: ")
        self.Apellido1_in = tk.Entry(self.formulario, width=30)
        self.Apellido2 = tk.Label(self.formulario, text="Segundo apellido: ")
        self.Apellido2_in = tk.Entry(self.formulario, width=30)
        self.Apellido1.grid(row=3, column=1, pady=5, sticky="e")
        self.Apellido1_in.grid(row=3, column=2, pady="5")
        self.Apellido2.grid(row=4, column=1, pady=5, sticky="e")
        self.Apellido2_in.grid(row=4, column=2, pady="5")

        # fecha de entrada y salida
        self.checkin = tk.Label(self.formulario, text="Fecha de llegada: ")
        self.checkin_in = DateEntry(
            self.formulario, width=15, date_pattern="dd-mm-yyyy"
        )
        self.checkout = tk.Label(self.formulario, text="Fecha de salida: ")
        self.checkout_in = DateEntry(
            self.formulario, width=15, date_pattern="dd-mm-yyyy"
        )
        self.checkin.grid(row=5, column=1, pady=5, sticky="e")
        self.checkin_in.grid(row=5, column=2, pady=5)
        self.checkout.grid(row=6, column=1, pady=5, sticky="e")
        self.checkout_in.grid(row=6, column=2, pady=5)

        # tipo de habitacion
        HABITACIONES = ["Individual", "Doble", "Triple"]
        self.tipo_hab = tk.Label(self.formulario, text="Tipo de habitacion: ")
        self.tipo_hab_in = ttk.Combobox(
            self.formulario,
            textvariable=self.combobox_hab,
            values=HABITACIONES,
            state="readonly",
        )
        self.tipo_hab.grid(row=7, column=1, pady=5, sticky="e")
        self.tipo_hab_in.grid(row=7, column=2, pady=5)

        """
        FIN FORMULARIO RESERVA
        """

        """
        FORMULARIO CARDEX
        """
        # nombre
        self.NombreC = tk.Label(self.form_cardex, text="Nombre: ")
        self.Nombre_inC = tk.Entry(self.form_cardex, width=20)
        self.NombreC.grid(row=2, column=1, pady=5, sticky="e")
        self.Nombre_inC.grid(row=2, column=2, pady=5)

        # apellidos
        self.Apellido1C = tk.Label(self.form_cardex, text="Primer apellido: ")
        self.Apellido1_inC = tk.Entry(self.form_cardex, width=30)
        self.Apellido2C = tk.Label(self.form_cardex, text="Segundo apellido: ")
        self.Apellido2_inC = tk.Entry(self.form_cardex, width=30)
        self.Apellido1C.grid(row=3, column=1, pady=5, sticky="e")
        self.Apellido1_inC.grid(row=3, column=2, pady=5)
        self.Apellido2C.grid(row=4, column=1, pady=5, sticky="e")
        self.Apellido2_inC.grid(row=4, column=2, pady=5)

        # fecha de nacimiento
        self.fdn = tk.Label(self.form_cardex, text="Fecha de nacimiento: ")
        self.fdn_in = DateEntry(self.form_cardex, width=20, date_pattern="dd-mm-yyyy")
        self.fdn.grid(row=5, column=1, pady=5, sticky="e")
        self.fdn_in.grid(row=5, column=2, pady=5)

        # dni, implementar funcion de verificacion de dni
        self.dni = tk.Label(self.form_cardex, text="DNI: ")
        self.dni_in = tk.Entry(self.form_cardex, width=30)
        self.dni.grid(row=6, column=1, pady=5, sticky="e")
        self.dni_in.grid(row=6, column=2, pady=5)

        # ciudad
        self.ciudad = tk.Label(self.form_cardex, text="Ciudad: ")
        self.ciudad_in = tk.Entry(self.form_cardex, width=30)
        self.ciudad.grid(row=7, column=1, pady=5, sticky="e")
        self.ciudad_in.grid(row=7, column=2, pady=5)

        # codigo postal
        self.cp = tk.Label(self.form_cardex, text="Codigo postal: ")
        self.cp_in = tk.Entry(self.form_cardex, width=10)
        self.cp.grid(row=8, column=1, pady=5, sticky="e")
        self.cp_in.grid(row=8, column=2, pady=5)

        # telefono
        self.tlf = tk.Label(self.form_cardex, text="Telefono: ")
        self.tlf_in = tk.Entry(self.form_cardex, width=15)
        self.tlf.grid(row=9, column=1, pady=5, sticky="e")
        self.tlf_in.grid(row=9, column=2, pady=5)

        # email
        self.email = tk.Label(self.form_cardex, text="Email: ")
        self.email_in = tk.Entry(self.form_cardex, width=30)
        self.email.grid(row=10, column=1, pady=5, sticky="e")
        self.email_in.grid(row=10, column=2, pady=5)

    # ocultar ventanas
    def toggle_rvas(self):
        if self.frame_bd_visible is True:
            self.frame_bd.grid_forget()
            self.frame_bd_visible = False

        else:
            self.frame_bd.grid(row=0, column=3, padx=20, pady=20, sticky="n")
            self.mostrar_reservas()
            self.frame_cardex.grid_forget()
            self.frame_bd_visible = True

    def toggle_cardex(self):
        if self.frame_cardex_visible is True:
            self.frame_cardex.grid_forget()
            self.frame_cardex_visible = False

        else:
            self.frame_cardex.grid(row=0, column=1, padx=20, pady=20, sticky="n")
            self.frame_bd.grid_forget()
            self.mostrar_cardex()
            self.frame_cardex_visible = True

    # limpiar formulario de reservas
    def limpiar(self):
        self.Nombre_in.delete(0, tk.END)
        self.Apellido1_in.delete(0, tk.END)
        self.Apellido2_in.delete(0, tk.END)
        self.checkin_in.set_date(datetime.date.today())
        self.checkout_in.set_date(datetime.date.today())
        self.combobox_hab.set("")
        self.reserva_id_editar = None
        self.btn_guardar_reserva.config(text="Crear reserva")
        self.estado.config(text="Crear nueva reserva...", fg="blue")

    def limpiar_fcardex(self):
        self.Nombre_inC.delete(0, tk.END)
        self.Apellido1_inC.delete(0, tk.END)
        self.Apellido2_inC.delete(0, tk.END)
        self.fdn_in.set_date(datetime.date.today())
        self.dni_in.delete(0, tk.END)
        self.ciudad_in.delete(0, tk.END)
        self.cp_in.delete(0, tk.END)
        self.tlf_in.delete(0, tk.END)
        self.email_in.delete(0, tk.END)
        self.cardex_id_editar = None
        self.btn_nuevo_cardex.config(text="Crear perfil")

    def mostrar_reservas(self):
        self.tabla_reservas.delete(*self.tabla_reservas.get_children())
        datos = self.gestor_bd.leer_reservas()
        for reserva in datos:
            self.tabla_reservas.insert("", tk.END, values=reserva)
        self.estado.config(text=f"Total de reservas: {len(datos)}")

    def mostrar_formulario(self):
        self.formulario.grid(row=0, column=60, padx=5, pady=5, sticky="e")

        """
        GESTION DE LAS RESERVAS
        """

    # crear reserva
    def crear_reserva(self):
        cr_nombre = self.Nombre_in.get()
        cr_Apellido1 = self.Apellido1_in.get()
        cr_Apellido2 = self.Apellido2_in.get()
        cr_checkin_obj = self.checkin_in.get_date()
        cr_checkout_obj = self.checkout_in.get_date()
        cr_checkin = cr_checkin_obj.strftime("%d-%m-%y")
        cr_checkout = cr_checkout_obj.strftime("%d-%m-%y")
        cr_tipo_hab = self.tipo_hab_in.get()
        self.estado.config(
            text=f"Se ha creado una reserva para {cr_nombre} {cr_Apellido1} {cr_Apellido2}. Entrada: {cr_checkin}. Salida: {cr_checkout}"
        )
        datos_reserva = (
            cr_nombre,
            cr_Apellido1,
            cr_Apellido2,
            cr_checkin,
            cr_checkout,
            cr_tipo_hab,
        )
        if self.reserva_id_editar is not None:
            rvas_a_actualizar = datos_reserva + (self.reserva_id_editar,)
            actualizado = self.gestor_bd.actualizar_reserva(rvas_a_actualizar)
            self.reserva_id_editar = None
        else:
            actualizado = self.gestor_bd.guardado(datos_reserva)

        if actualizado:
            self.estado.config(text="Guardado en la base de datos")
            self.mostrar_reservas()
            self.limpiar()
        else:
            self.estado.config(text="No se ha podido guardar en la base de datos")

    # editar la reserva
    def editar_reserva(self, event=None):
        seleccion = self.tabla_reservas.selection()
        print(f"Se ha seleccionado: {seleccion}")
        if seleccion:
            self.mostrar_formulario()
            self.actualizar_datos(seleccion)
        else:
            self.estado.config(text="Selecciona una reserva para modificarla")

        # para actualizar los datos dentro de la tabla

    def actualizar_datos(self, seleccion):
        valores = self.tabla_reservas.item(seleccion)["values"]
        reserva_id = valores[0]
        checkin_string = valores[4]
        checkout_string = valores[5]
        checkin_obj = datetime.datetime.strptime(checkin_string, "%d-%m-%y").date()
        checkout_obj = datetime.datetime.strptime(checkout_string, "%d-%m-%y").date()

        self.reserva_id_editar = reserva_id
        self.btn_guardar_reserva.config(text="Guardar cambios")

        self.Nombre_in.delete(0, tk.END)
        self.Apellido1_in.delete(0, tk.END)
        self.Apellido2_in.delete(0, tk.END)
        self.combobox_hab.set("")

        self.Nombre_in.insert(0, valores[1])
        self.Apellido1_in.insert(0, valores[2])
        self.Apellido2_in.insert(0, valores[3])
        self.checkin_in.set_date(checkin_obj)
        self.checkout_in.set_date(checkout_obj)
        self.combobox_hab.set(valores[6])

    # eliminar reserva
    def eliminar_reserva_click(self):
        seleccion = self.tabla_reservas.selection()
        if seleccion:
            valores = self.tabla_reservas.item(seleccion)["values"]
            reserva_id = valores[0]
            r_borrada = self.gestor_bd.eliminar_reserva(reserva_id)
            if r_borrada:
                self.estado.config(text=f"Reserva {reserva_id} eliminada.", fg="green")
                self.mostrar_reservas()
            else:
                self.estado.config(
                    text=f"La reserva {reserva_id} no ha podido eliminarse"
                )
        else:
            self.estado.config(text=f"Debe seleccionar una reserva para eliminar.")

        # funciones del cardex

    def crear_cardex(self):
        cx_nombre = self.Nombre_inC.get()
        cx_apellido1 = self.Apellido1_inC.get()
        cx_apellido2 = self.Apellido2_inC.get()
        cx_fdn_obj = self.fdn_in.get_date()
        cx_fdn = cx_fdn_obj.strftime("%d-%m-%y")
        cx_dni = self.dni_in.get()
        cx_ciudad = self.ciudad_in.get()
        cx_cp = self.cp_in.get()
        cx_tlf = self.tlf_in.get()
        cx_email = self.email_in.get()
        datos_perfil = (
            cx_nombre,
            cx_apellido1,
            cx_apellido2,
            cx_fdn,
            cx_dni,
            cx_ciudad,
            cx_cp,
            cx_tlf,
            cx_email,
        )
        if self.cardex_id_editar is not None:
            cardex_a_actualizar = datos_perfil + (self.cardex_id_editar,)
            c_actualizado = self.gestor_cardex.actualizar_cardex(cardex_a_actualizar)
            self.cardex_id_editar = None

        else:
            c_actualizado = self.gestor_cardex.guardado_c(datos_perfil)

        if c_actualizado:
            self.estado.config(text="Perfil guardado")
            self.limpiar_fcardex()
        else:
            self.estado.config(text="No se ha podido guardar")
        self.mostrar_cardex()

    def mostrar_cardex(self):
        self.tabla_cardex.delete(*self.tabla_cardex.get_children())
        datos_perfil = self.gestor_cardex.leer_cardex()
        for perfil in datos_perfil:
            self.tabla_cardex.insert("", tk.END, values=perfil)
        self.estado.config(text=f"Total de perfiles: {len(datos_perfil)}")

    def editar_cardex(self, event=None):
        seleccion_cardex = self.tabla_cardex.selection()
        print(f"Se ha seleccionado {seleccion_cardex}")
        if seleccion_cardex:
            self.actualizar_cardex(seleccion_cardex)
        else:
            self.estado.config("Selecciona un perfil para modificarlo.")

    def actualizar_cardex(self, seleccion_cardex):
        valores_cardex = self.tabla_cardex.item(seleccion_cardex)["values"]
        cardex_id = valores_cardex[0]
        fdn_string = valores_cardex[4]
        fdn_obj = datetime.datetime.strptime(fdn_string, "%d-%m-%y").date()

        self.cardex_id_editar = cardex_id
        self.btn_crear_perfil.config(text="Guardar cambios")
        self.Nombre_inC.delete(0, tk.END)
        self.Apellido1_inC.delete(0, tk.END)
        self.Apellido2_inC.delete(0, tk.END)
        self.fdn_in
        self.dni_in.delete(0, tk.END)
        self.ciudad_in.delete(0, tk.END)
        self.cp_in.delete(0, tk.END)
        self.tlf_in.delete(0, tk.END)
        self.email_in.delete(0, tk.END)

        self.Nombre_inC.insert(0, valores_cardex[1])
        self.Apellido1_inC.insert(0, valores_cardex[2])
        self.Apellido2_inC.insert(0, valores_cardex[3])
        self.fdn_in.set_date(fdn_obj)
        self.dni_in.insert(0, valores_cardex[5])
        self.ciudad_in.insert(0, valores_cardex[6])
        self.cp_in.insert(0, valores_cardex[7])
        self.tlf_in.insert(0, valores_cardex[8])
        self.email_in.insert(0, valores_cardex[9])

    def eliminar_cardex(self):
        seleccion_c = self.tabla_cardex.selection()
        if seleccion_c:
            valores_c = self.tabla_cardex.item(seleccion_c)["values"]
            cardex_id = valores_c[0]
            c_borrada = self.gestor_cardex.eliminar_cardex(cardex_id)
            if c_borrada:
                self.estado.config(text=f"Perfil {cardex_id} eliminado")
                self.mostrar_cardex()
            else:
                self.estado.config(
                    text=f"El perfil {cardex_id} no ha podido eliminarse"
                )
        else:
            self.estado.config(text=f"Debe seleccionar un perfil para eliminar.")

    def iniciar(self):
        self.root.mainloop()  # para que siga corriendo la ventana


if __name__ == "__main__":
    app = Hotel()
    app.iniciar()
