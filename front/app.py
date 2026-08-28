"""
Sistema de Registro de Usuarios (Frontend Tkinter - Consumo API REST Flask)
------------------------------------------------------------------------
- Ventana de acceso (login) de Administrador (Local)
- Ventana de Registro de Usuarios (15 datos personales, 30 preguntas Sí/No,
  4 datos financieros relacionados con pagos)
- Ventana de Consulta (ver usuarios registrados consumo desde API backend)

Para ejecutar:
    python front/app.py
"""

import datetime
import requests
import tkinter as tk
from tkinter import ttk, messagebox

# ----------------------------------------------------------------------
# CONFIGURACIÓN GENERAL Y ENDPOINTS API
# ----------------------------------------------------------------------

API_URL = "http://localhost:5000/api/usuarios"
MAX_USUARIOS = 6  # Límite de usuarios a registrar

ADMIN_USUARIO_DEFECTO = "admin"
ADMIN_PASSWORD_DEFECTO = "admin123"

# 15 datos personales -> (clave_columna, etiqueta_visible)
CAMPOS_PERSONALES = [
    ("nombre", "Nombre"),
    ("apellido", "Apellido"),
    ("tipo_documento", "Tipo de documento"),
    ("numero_documento", "Número de documento"),
    ("fecha_nacimiento", "Fecha de nacimiento (DD/MM/AAAA)"),
    ("genero", "Género"),
    ("estado_civil", "Estado civil"),
    ("nacionalidad", "Nacionalidad"),
    ("direccion", "Dirección"),
    ("ciudad", "Ciudad"),
    ("departamento", "Departamento / Estado"),
    ("telefono", "Teléfono"),
    ("correo", "Correo electrónico"),
    ("ocupacion", "Ocupación"),
    ("nivel_educativo", "Nivel educativo"),
]

# 4 datos financieros relacionados con pagos -> (clave_columna, etiqueta_visible)
NUM_COPAGOS = 4

SERVICIOS_SUGERIDOS = [
    "Consulta General",
    "Consulta Especializada",
    "Radiografía de Tórax",
    "Laboratorio Clínico",
    "Ecografía",
    "Electrocardiograma",
    "Terapia Física",
    "Odontología",
    "Urgencias",
    "Hospitalización",
    "Cirugía Ambulatoria",
    "Medicamentos",
]

# 30 preguntas de Sí / No
PREGUNTAS_SINO = [
    "¿Cuenta con documento de identidad vigente?",
    "¿Tiene seguro médico?",
    "¿Padece alguna alergia?",
    "¿Toma algún medicamento de forma habitual?",
    "¿Ha sido operado alguna vez?",
    "¿Fuma?",
    "¿Consume bebidas alcohólicas?",
    "¿Realiza actividad física regularmente?",
    "¿Tiene alguna discapacidad?",
    "¿Cuenta con vehículo propio?",
    "¿Tiene vivienda propia?",
    "¿Vive con su familia?",
    "¿Tiene personas a cargo?",
    "¿Cuenta con acceso a internet en casa?",
    "¿Posee cuenta bancaria?",
    "¿Tiene tarjeta de crédito?",
    "¿Ha tomado créditos anteriormente?",
    "¿Se encuentra empleado actualmente?",
    "¿Tiene experiencia laboral previa?",
    "¿Cuenta con estudios superiores?",
    "¿Habla otro idioma además del materno?",
    "¿Ha viajado fuera del país?",
    "¿Tiene antecedentes judiciales?",
    "¿Autoriza el uso de sus datos personales?",
    "¿Acepta los términos y condiciones?",
    "¿Desea recibir notificaciones por correo?",
    "¿Desea recibir notificaciones por SMS?",
    "¿Tiene referencias personales?",
    "¿Cuenta con contacto de emergencia registrado?",
    "¿Confirma que la información suministrada es verídica?",
]

assert len(CAMPOS_PERSONALES) == 15
assert NUM_COPAGOS == 4
assert len(PREGUNTAS_SINO) == 30


# ----------------------------------------------------------------------
# CAPA DE INTEGRACIÓN API BACKEND
# ----------------------------------------------------------------------

def validar_admin(usuario, password):
    return usuario == ADMIN_USUARIO_DEFECTO and password == ADMIN_PASSWORD_DEFECTO


def api_obtener_usuarios():
    """Consulta la lista de usuarios al backend Flask mediante GET."""
    try:
        response = requests.get(API_URL, timeout=5)
        if response.status_code == 200:
            return response.json()
        else:
            messagebox.showerror("Error de API", f"Error del servidor: Status {response.status_code}")
            return []
    except requests.exceptions.RequestException as e:
        messagebox.showerror("Error de Conexión", f"No se pudo conectar con el backend Flask:\n{e}")
        return []


def api_insertar_usuario(datos: dict):
    """Envía un objeto JSON con los datos del nuevo usuario al backend mediante POST."""
    try:
        response = requests.post(API_URL, json=datos, timeout=5)
        if response.status_code in (200, 201):
            return True
        else:
            messagebox.showerror("Error de API", f"No se pudo crear el usuario: {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        messagebox.showerror("Error de Conexión", f"No se pudo conectar con el backend Flask:\n{e}")
        return False


def contar_usuarios():
    usuarios = api_obtener_usuarios()
    return len(usuarios)


# ----------------------------------------------------------------------
# VENTANA DE LOGIN
# ----------------------------------------------------------------------

class VentanaLogin(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Acceso Administrador")
        self.geometry("380x260")
        self.resizable(False, False)

        contenedor = ttk.Frame(self, padding=25)
        contenedor.pack(expand=True, fill="both")

        ttk.Label(contenedor, text="Ingreso de Administrador", font=("Segoe UI", 14, "bold")).pack(pady=(0, 20))

        ttk.Label(contenedor, text="Usuario:").pack(anchor="w")
        self.entry_usuario = ttk.Entry(contenedor)
        self.entry_usuario.pack(fill="x", pady=(0, 10))
        self.entry_usuario.insert(0, ADMIN_USUARIO_DEFECTO)

        ttk.Label(contenedor, text="Contraseña:").pack(anchor="w")
        self.entry_password = ttk.Entry(contenedor, show="*")
        self.entry_password.pack(fill="x", pady=(0, 15))

        ttk.Button(contenedor, text="Ingresar", command=self.intentar_login).pack(fill="x")

        ttk.Label(
            contenedor,
            text=f"(Usuario por defecto: {ADMIN_USUARIO_DEFECTO} / {ADMIN_PASSWORD_DEFECTO})",
            font=("Segoe UI", 8),
            foreground="gray",
        ).pack(pady=(15, 0))

        self.bind("<Return>", lambda e: self.intentar_login())
        self.entry_usuario.focus_set()

    def intentar_login(self):
        usuario = self.entry_usuario.get().strip()
        password = self.entry_password.get().strip()

        if not usuario or not password:
            messagebox.showwarning("Datos incompletos", "Ingresa usuario y contraseña.")
            return

        if validar_admin(usuario, password):
            self.destroy()
            app = VentanaPrincipal()
            app.mainloop()
        else:
            messagebox.showerror("Acceso denegado", "Usuario o contraseña incorrectos.")
            self.entry_password.delete(0, tk.END)


# ----------------------------------------------------------------------
# VENTANA PRINCIPAL (Registro + Consulta)
# ----------------------------------------------------------------------

class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Registro de Usuarios")
        self.geometry("900x650")

        notebook = ttk.Notebook(self)
        notebook.pack(expand=True, fill="both")

        self.tab_registro = FormularioRegistro(notebook, on_guardado=self.refrescar_tabla)
        self.tab_consulta = TablaUsuarios(notebook)

        notebook.add(self.tab_registro, text="Registrar Usuario")
        notebook.add(self.tab_consulta, text="Ver Usuarios Registrados")

    def refrescar_tabla(self):
        self.tab_consulta.cargar_datos()


class FormularioRegistro(ttk.Frame):
    TITULOS_PASO = [
        "Paso 1 de 3: Datos Personales",
        "Paso 2 de 3: Datos Médicos",
        "Paso 3 de 3: Historial Financiero",
    ]

    def __init__(self, parent, on_guardado):
        super().__init__(parent, padding=10)
        self.on_guardado = on_guardado
        self.vars_personales = {}
        self.vars_sino = {}
        self.vars_financieros = {}
        self.paso_actual = 0

        self.label_contador = ttk.Label(self, text="", font=("Segoe UI", 10, "bold"))
        self.label_contador.pack(anchor="w", pady=(0, 5))
        self.actualizar_contador()

        self.label_paso = ttk.Label(self, text="", font=("Segoe UI", 11, "bold"))
        self.label_paso.pack(anchor="w", pady=(0, 10))

        self.contenedor_pasos = ttk.Frame(self)
        self.contenedor_pasos.pack(expand=True, fill="both")

        self.pagina_personal = self._crear_pagina_personal(self.contenedor_pasos)
        self.pagina_medica = self._crear_pagina_medica(self.contenedor_pasos)
        self.pagina_financiera = self._crear_pagina_financiera(self.contenedor_pasos)
        self.paginas = [self.pagina_personal, self.pagina_medica, self.pagina_financiera]

        barra_nav = ttk.Frame(self)
        barra_nav.pack(fill="x", pady=(10, 0))
        self.btn_atras = ttk.Button(barra_nav, text="< Atrás", command=self._atras)
        self.btn_atras.pack(side="left")
        self.btn_siguiente = ttk.Button(barra_nav, text="Siguiente >", command=self._avanzar)
        self.btn_siguiente.pack(side="right")

        self._mostrar_paso(0)

    def _crear_area_scroll(self, parent):
        contenedor = ttk.Frame(parent)
        canvas = tk.Canvas(contenedor, borderwidth=0, highlightthickness=0)
        scrollbar = ttk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)
        frame_interno = ttk.Frame(canvas)
        frame_interno.bind(
            "<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=frame_interno, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        return contenedor, frame_interno

    def _crear_pagina_personal(self, parent):
        pagina, interno = self._crear_area_scroll(parent)
        ttk.Label(interno, text="Datos Personales", font=("Segoe UI", 12, "bold")).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(5, 10)
        )
        fila = 1
        for clave, etiqueta in CAMPOS_PERSONALES:
            ttk.Label(interno, text=etiqueta + ":").grid(row=fila, column=0, sticky="w", padx=5, pady=3)
            var = tk.StringVar()
            entry = ttk.Entry(interno, textvariable=var, width=40)
            entry.grid(row=fila, column=1, sticky="w", padx=5, pady=3)
            entry.bind("<Return>", self._tecla_enter)
            self.vars_personales[clave] = var
            fila += 1
        return pagina

    def _crear_pagina_medica(self, parent):
        pagina, interno = self._crear_area_scroll(parent)
        ttk.Label(interno, text="Datos Médicos", font=("Segoe UI", 12, "bold")).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(5, 10)
        )
        fila = 1
        for i, pregunta in enumerate(PREGUNTAS_SINO):
            ttk.Label(interno, text=f"{i+1}. {pregunta}", wraplength=450, justify="left").grid(
                row=fila, column=0, sticky="w", padx=5, pady=3
            )
            var = tk.StringVar(value="No")
            combo = ttk.Combobox(interno, textvariable=var, values=["Sí", "No"], width=8, state="readonly")
            combo.grid(row=fila, column=1, sticky="w", padx=5, pady=3)
            combo.bind("<Return>", self._tecla_enter)
            self.vars_sino[f"q{i+1}"] = var
            fila += 1
        return pagina

    def _crear_pagina_financiera(self, parent):
        pagina, interno = self._crear_area_scroll(parent)
        ttk.Label(interno, text="Historial Financiero", font=("Segoe UI", 12, "bold")).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(5, 4)
        )
        ttk.Label(
            interno,
            text="Registra el historial de copagos del paciente (servicio, valor, fecha y estado).",
            foreground="gray"
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 10))

        self.labels_preview_copago = {}
        fila = 2
        for i in range(1, NUM_COPAGOS + 1):
            marco = ttk.LabelFrame(interno, text=f"Copago #{i}", padding=10)
            marco.grid(row=fila, column=0, columnspan=2, sticky="we", padx=5, pady=8)
            fila += 1

            ttk.Label(marco, text="Servicio:").grid(row=0, column=0, sticky="w", padx=5, pady=3)
            var_servicio = tk.StringVar()
            combo_servicio = ttk.Combobox(
                marco, textvariable=var_servicio, values=SERVICIOS_SUGERIDOS, width=30, state="normal"
            )
            combo_servicio.grid(row=0, column=1, sticky="w", padx=5, pady=3)
            combo_servicio.bind("<Return>", self._tecla_enter)

            ttk.Label(marco, text="Valor del copago ($):").grid(row=1, column=0, sticky="w", padx=5, pady=3)
            var_monto = tk.StringVar()
            entry_monto = ttk.Entry(marco, textvariable=var_monto, width=20)
            entry_monto.grid(row=1, column=1, sticky="w", padx=5, pady=3)
            entry_monto.bind("<Return>", self._tecla_enter)

            ttk.Label(marco, text="Fecha (DD/MM/AAAA):").grid(row=2, column=0, sticky="w", padx=5, pady=3)
            var_fecha = tk.StringVar()
            entry_fecha = ttk.Entry(marco, textvariable=var_fecha, width=20)
            entry_fecha.grid(row=2, column=1, sticky="w", padx=5, pady=3)
            entry_fecha.bind("<Return>", self._tecla_enter)

            ttk.Label(marco, text="Estado:").grid(row=3, column=0, sticky="w", padx=5, pady=3)
            var_estado = tk.StringVar(value="Pendiente")
            combo_estado = ttk.Combobox(
                marco, textvariable=var_estado, values=["Pagado", "Pendiente", "Vencido"],
                width=18, state="readonly"
            )
            combo_estado.grid(row=3, column=1, sticky="w", padx=5, pady=3)
            combo_estado.bind("<Return>", self._tecla_enter)

            label_preview = ttk.Label(marco, text="Copago por ___ : $0", font=("Segoe UI", 9, "italic"), foreground="#0a5")
            label_preview.grid(row=4, column=0, columnspan=2, sticky="w", padx=5, pady=(6, 0))
            self.labels_preview_copago[i] = label_preview

            actualizar = lambda *a, i=i, ls=var_servicio, lm=var_monto: self._actualizar_preview_copago(i, ls, lm)
            var_servicio.trace_add("write", actualizar)
            var_monto.trace_add("write", actualizar)

            self.vars_financieros[f"copago{i}_servicio"] = var_servicio
            self.vars_financieros[f"copago{i}_monto"] = var_monto
            self.vars_financieros[f"copago{i}_fecha"] = var_fecha
            self.vars_financieros[f"copago{i}_estado"] = var_estado

        return pagina

    def _actualizar_preview_copago(self, indice, var_servicio, var_monto):
        servicio = var_servicio.get().strip() or "___"
        monto = var_monto.get().strip() or "0"
        self.labels_preview_copago[indice].config(text=f"Copago por {servicio}: ${monto}")

    def _tecla_enter(self, event=None):
        self._avanzar()

    def _mostrar_paso(self, indice):
        for pagina in self.paginas:
            pagina.pack_forget()
        self.paginas[indice].pack(expand=True, fill="both")
        self.paso_actual = indice
        self.label_paso.config(text=self.TITULOS_PASO[indice])
        self.btn_atras.config(state="normal" if indice > 0 else "disabled")
        self.btn_siguiente.config(text="Guardar Usuario" if indice == 2 else "Siguiente >")

    def _atras(self):
        if self.paso_actual > 0:
            self._mostrar_paso(self.paso_actual - 1)

    def _avanzar(self):
        if self.paso_actual == 0:
            if not self._validar_paso_personal():
                return
            self._mostrar_paso(1)
        elif self.paso_actual == 1:
            self._mostrar_paso(2)
        elif self.paso_actual == 2:
            self.guardar()

    def _validar_paso_personal(self):
        nombre = self.vars_personales["nombre"].get().strip()
        apellido = self.vars_personales["apellido"].get().strip()
        documento = self.vars_personales["numero_documento"].get().strip()
        if not nombre or not apellido or not documento:
            messagebox.showwarning(
                "Datos incompletos",
                "Los campos Nombre, Apellido y Número de documento son obligatorios."
            )
            return False
        return True

    def actualizar_contador(self):
        total = contar_usuarios()
        self.label_contador.config(text=f"Usuarios registrados: {total} / {MAX_USUARIOS}")

    def limpiar_formulario(self):
        for var in self.vars_personales.values():
            var.set("")
        for var in self.vars_sino.values():
            var.set("No")
        for clave, var in self.vars_financieros.items():
            if clave.endswith("_estado"):
                var.set("Pendiente")
            else:
                var.set("")
        for i in range(1, NUM_COPAGOS + 1):
            self.labels_preview_copago[i].config(text="Copago por ___ : $0")

    def guardar(self):
        total_actual = contar_usuarios()
        if total_actual >= MAX_USUARIOS:
            messagebox.showwarning(
                "Límite alcanzado",
                f"Ya se registraron los {MAX_USUARIOS} usuarios permitidos."
            )
            return

        if not self._validar_paso_personal():
            self._mostrar_paso(0)
            return

        datos = {}
        for clave, var in self.vars_personales.items():
            datos[clave] = var.get().strip()
        for clave, var in self.vars_sino.items():
            datos[clave] = var.get()
        for clave, var in self.vars_financieros.items():
            datos[clave] = var.get().strip()

        exito = api_insertar_usuario(datos)
        if exito:
            messagebox.showinfo("Éxito", "Usuario registrado correctamente en la API.")
            self.limpiar_formulario()
            self.actualizar_contador()
            self.on_guardado()
            self._mostrar_paso(0)


class TablaUsuarios(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding=10)

        barra = ttk.Frame(self)
        barra.pack(fill="x", pady=(0, 10))
        ttk.Button(barra, text="Actualizar", command=self.cargar_datos).pack(side="left")
        ttk.Button(barra, text="Ver detalle", command=self.ver_detalle).pack(side="left", padx=5)

        columnas = ("id", "nombre", "apellido", "numero_documento", "telefono", "fecha_registro")
        self.tree = ttk.Treeview(self, columns=columnas, show="headings", height=20)
        encabezados = {
            "id": "ID",
            "nombre": "Nombre",
            "apellido": "Apellido",
            "numero_documento": "Documento",
            "telefono": "Teléfono",
            "fecha_registro": "Fecha de registro",
        }
        for col in columnas:
            self.tree.heading(col, text=encabezados[col])
            self.tree.column(col, width=140, anchor="w")

        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.cargar_datos()

    def cargar_datos(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for fila in api_obtener_usuarios():
            self.tree.insert("", "end", values=(
                fila.get("id", ""),
                fila.get("nombre", ""),
                fila.get("apellido", ""),
                fila.get("numero_documento", ""),
                fila.get("telefono", ""),
                fila.get("fecha_registro", "")
            ))

    def _fila_seleccionada(self):
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showinfo("Selecciona un usuario", "Primero selecciona un usuario de la lista.")
            return None
        return self.tree.item(seleccion[0])["values"]

    def ver_detalle(self):
        valores = self._fila_seleccionada()
        if not valores:
            return
        id_usuario = valores[0]
        usuarios = api_obtener_usuarios()
        usuario = next((u for u in usuarios if u.get("id") == id_usuario), None)
        if usuario is None:
            return

        ventana = tk.Toplevel(self)
        ventana.title(f"Detalle - Usuario #{id_usuario}")
        ventana.geometry("500x600")

        canvas = tk.Canvas(ventana, borderwidth=0, highlightthickness=0)
        scrollbar = ttk.Scrollbar(ventana, orient="vertical", command=canvas.yview)
        frame = ttk.Frame(canvas, padding=15)
        frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        fila = 0
        ttk.Label(frame, text="Datos Personales", font=("Segoe UI", 11, "bold")).grid(row=fila, column=0, columnspan=2, sticky="w", pady=(0, 8))
        fila += 1
        for clave, etiqueta in CAMPOS_PERSONALES:
            ttk.Label(frame, text=etiqueta + ":", font=("Segoe UI", 9, "bold")).grid(row=fila, column=0, sticky="nw", pady=2)
            ttk.Label(frame, text=str(usuario.get(clave) or "-"), wraplength=280, justify="left").grid(row=fila, column=1, sticky="nw", pady=2)
            fila += 1

        ttk.Label(frame, text="Datos Médicos", font=("Segoe UI", 11, "bold")).grid(row=fila, column=0, columnspan=2, sticky="w", pady=(12, 8))
        fila += 1
        for i, pregunta in enumerate(PREGUNTAS_SINO):
            ttk.Label(frame, text=f"{i+1}. {pregunta}", wraplength=280, justify="left").grid(row=fila, column=0, sticky="nw", pady=2)
            ttk.Label(frame, text=str(usuario.get(f"q{i+1}") or "-")).grid(row=fila, column=1, sticky="nw", pady=2)
            fila += 1

        ttk.Label(frame, text="Historial Financiero", font=("Segoe UI", 11, "bold")).grid(row=fila, column=0, columnspan=2, sticky="w", pady=(12, 8))
        fila += 1
        for i in range(1, NUM_COPAGOS + 1):
            servicio = usuario.get(f"copago{i}_servicio") or ""
            monto = usuario.get(f"copago{i}_monto") or ""
            fecha = usuario.get(f"copago{i}_fecha") or "-"
            estado = usuario.get(f"copago{i}_estado") or "-"
            if not servicio and not monto:
                continue
            texto = f"Copago por {servicio or '(sin servicio)'}: ${monto or '0'}"
            ttk.Label(frame, text=texto, font=("Segoe UI", 9, "bold")).grid(row=fila, column=0, columnspan=2, sticky="nw", pady=(6, 0))
            fila += 1
            ttk.Label(frame, text=f"Fecha: {fecha}    Estado: {estado}", foreground="gray").grid(
                row=fila, column=0, columnspan=2, sticky="nw", pady=(0, 2)
            )
            fila += 1


# ----------------------------------------------------------------------
# PUNTO DE ENTRADA
# ----------------------------------------------------------------------

if __name__ == "__main__":
    login = VentanaLogin()
    login.mainloop()