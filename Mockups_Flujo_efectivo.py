import streamlit as st
import pandas as pd
from datetime import date

# Configuración de la página
st.set_page_config(page_title="Gestión de Flujo de Efectivo", layout="wide")

# --- BARRA LATERAL (Navegación) ---
st.sidebar.title("Menú Principal")
opcion = st.sidebar.radio("Seleccione una pantalla:", 
    ["Panel de Operaciones", "Ingreso de Movimientos", "Tablas Paramétricas"])

# --- PANTALLA 1: PANEL DE OPERACIONES ---
if opcion == "Panel de Operaciones":
    st.header("Panel de Operaciones Diarias")
    
    # Estado del día [cite: 28, 29]
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("**Estado del Día:** ABIERTO")
    with col2:
        if st.button("Finalizar Cierre del Día"):
            st.success("Recalculando saldos finales...") # [cite: 30, 31]
    with col3:
        st.button("Reapertura / Operación Retroactiva", help="Recalcula desde fecha específica") # [cite: 31]

    st.subheader("Resumen de Saldos por Cuenta")
    # Simulación de tabla de saldos [cite: 10]
    data_saldos = {
        "No. Cuenta": ["123456789", "987654321", "555666777"],
        "Compañía": ["1 - Capi", "2 - Bolívar", "99 - Grupo"],
        "Moneda": ["COP", "USD", "COP"],
        "Saldo Inicial": [150000, 5000, 200000],
        "Saldo Final (Proyectado)": [165000, 4850, 210000]
    }
    st.table(pd.DataFrame(data_saldos))

# --- PANTALLA 2: INGRESO DE MOVIMIENTOS ---
elif opcion == "Ingreso de Movimientos":
    st.header("Captura de Movimientos")
    
    tab1, tab2 = st.tabs(["Ingreso Manual", "Carga PORFIN (Semiautomático)"])
    
    with tab1:
        st.subheader("Nueva Transacción Manual") # [cite: 33, 34]
        with st.form("form_manual"):
            col_a, col_b = st.columns(2)
            with col_a:
                cuenta = st.selectbox("Cuenta Contable", ["Seleccione...", "123456789 - Davivienda", "987654321 - Citibank"])
                concepto = st.selectbox("Concepto", ["Seleccione...", "Ingreso Venta", "Traslado", "Gasto Administrativo"])
            with col_b:
                valor = st.number_input("Valor Original", min_value=0.0)
                trm = st.number_input("TRM Aplicada (Solo USD)", value=3950.0) # [cite: 35]
            
            # Lógica automática [cite: 36]
            st.write(f"**Cálculo 4x1000 sugerido:** ${valor * 0.004}")
            
            if st.form_submit_button("Registrar Movimiento"):
                st.success("Movimiento registrado en tabla de Transacciones con auditoría.") # [cite: 86]

    with tab2:
        st.subheader("Procesamiento de Archivo PORFIN") # [cite: 62, 63]
        archivo = st.file_uploader("Subir archivo generado por PORFIN", type=["csv", "xlsx"])
        if archivo:
            st.warning("Intervención Humana Requerida: Asigne las cuentas destino a los conceptos homologados.") # 
            # Simulación de tabla temporal [cite: 10]
            df_tmp = pd.DataFrame({
                "Concepto PORFIN": ["C001", "C002"],
                "Valor": [50000, 120000],
                "Cuenta Destino": ["Asignar...", "Asignar..."]
            })
            st.data_editor(df_tmp) # Permite editar la cuenta directamente [cite: 10]

# --- PANTALLA 3: TABLAS PARAMÉTRICAS ---
elif opcion == "Tablas Paramétricas":
    st.header("Administración del Sistema")
    
    sub_tab = st.radio("Maestras:", ["Cuentas", "Conceptos", "Homologación PORFIN"], horizontal=True)
    
    if sub_tab == "Cuentas":
        st.subheader("Maestra de Cuentas Contables") # [cite: 7]
        st.button("Añadir Nueva Cuenta")
        data_cuentas = {
            "No. Cuenta": ["123456789", "987654321"],
            "Banco": ["Davivienda", "Citibank"],
            "Tipo": ["Corriente", "Centralizadora"], # [cite: 90]
            "Moneda": ["COP", "USD"],
            "Estado": ["Activo", "Activo"] # [cite: 88]
        }
        st.dataframe(pd.DataFrame(data_cuentas))
        
    elif sub_tab == "Conceptos":
        st.subheader("Configuración de Conceptos") # [cite: 7]
        st.write("Defina si aplica 4x1000 e indicadores I/E/IE.")
        # Simulación de edición con auditoría [cite: 86]
        df_conc = pd.DataFrame({
            "Código": ["TRNS", "4X10", "TRF"],
            "Descripción": ["Traslado", "Impuesto 4x1000", "Transferencia"],
            "Indicador": ["IE", "E", "IE"],
            "Aplica 4x1000": [True, False, True]
        })
        st.data_editor(df_conc)