
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==================================================
# 1. KONFIGURASI HALAMAN
# ==================================================

st.set_page_config(
    page_title="IT Support Ticket Dashboard",
    page_icon="🖥️",
    layout="wide",
    initial_sidebar_state="expanded"
)



# ==================================================
# 2. CUSTOM CSS - BLACK TEXT OFFICE THEME
# ==================================================

st.markdown("""
<style>

/* =====================================
   BACKGROUND UTAMA
===================================== */

.stApp {
    background-color: #F4F7FB !important;
    color: #111111 !important;
}

header[data-testid="stHeader"] {
    background-color: #F4F7FB !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* =====================================
   SEMUA TULISAN BERWARNA HITAM
===================================== */

.stApp,
.stApp p,
.stApp span,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp div,
.stApp li,
.stApp small {
    color: #111111 !important;
}

/* Judul */
.main h1,
.main h2,
.main h3 {
    color: #111111 !important;
    font-weight: 700 !important;
}

/* =====================================
   SIDEBAR BIRU MUDA
===================================== */

section[data-testid="stSidebar"] {
    background-color: #DCE8F7 !important;
}

section[data-testid="stSidebar"] * {
    color: #111111 !important;
}

/* Garis sidebar */
section[data-testid="stSidebar"] hr {
    border-color: #AABBD0 !important;
}

/* =====================================
   KARTU STATISTIK
===================================== */

div[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D5DFEA !important;
    border-radius: 12px !important;
    padding: 18px !important;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricValue"],
div[data-testid="stMetricDelta"] {
    color: #111111 !important;
}

/* =====================================
   FILTER DAN INPUT
===================================== */

div[data-testid="stSelectbox"] label {
    color: #111111 !important;
}

div[data-baseweb="select"] * {
    color: #111111 !important;
}

div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
}

/* =====================================
   TABEL DATA
===================================== */

div[data-testid="stDataFrame"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D5DFEA !important;
    border-radius: 10px !important;
}

/* =====================================
   TOMBOL DOWNLOAD CSV
===================================== */

div[data-testid="stDownloadButton"] button {
    background-color: #DCE8F7 !important;
    color: #111111 !important;
    border: 1px solid #AABBD0 !important;
    border-radius: 8px !important;
    padding: 10px 18px !important;
    font-weight: 700 !important;
}

div[data-testid="stDownloadButton"] button * {
    color: #111111 !important;
}

div[data-testid="stDownloadButton"] button:hover {
    background-color: #C5D8EF !important;
}

/* =====================================
   PEMBATAS
===================================== */

hr {
    border-color: #D5DFEA !important;
}


/* =====================================
   SIDEBAR - NAVY BLUE
===================================== */

section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div,
section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    background-color: #17365D !important;
}

/* Semua tulisan sidebar */
section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* Tulisan deskripsi dan versi */
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #E0EAF5 !important;
}

/* Garis pemisah sidebar */
section[data-testid="stSidebar"] hr {
    border-color: #607B9B !important;
}

</style>
""", unsafe_allow_html=True)



# ==================================================
# 3. MEMBACA DATA CSV
# ==================================================

@st.cache_data
def load_data():
    df = pd.read_csv("data/tickets.csv")
    df["Tanggal"] = pd.to_datetime(df["Tanggal"])
    return df


df = load_data()


# ==================================================
# 4. SIDEBAR
# ==================================================

with st.sidebar:

    st.title("🖥️ IT SUPPORT")

    st.caption("Ticket Analysis System")

    st.divider()

    st.markdown("### Dashboard")

    st.markdown("📊 Overview")
    st.markdown("📋 Ticket Reports")
    st.markdown("📈 Data Analysis")

    st.divider()

    st.caption("IT Support Ticket Dashboard")
    st.caption("Version 1.0")


# ==================================================
# 5. HEADER DASHBOARD
# ==================================================

st.title("IT Support Ticket Analysis")

st.markdown(
    "Dashboard untuk memantau dan menganalisis "
    "laporan permasalahan perangkat IT."
)

st.divider()


# ==================================================
# 6. FILTER DATA
# ==================================================

st.subheader("Filter Laporan")

col_filter1, col_filter2 = st.columns(2)

with col_filter1:

    selected_device = st.selectbox(
        "Pilih Perangkat",
        ["Semua"] + sorted(df["Perangkat"].unique().tolist())
    )

with col_filter2:

    selected_status = st.selectbox(
        "Pilih Status",
        ["Semua"] + sorted(df["Status"].unique().tolist())
    )


filtered_df = df.copy()

if selected_device != "Semua":

    filtered_df = filtered_df[
        filtered_df["Perangkat"] == selected_device
    ]

if selected_status != "Semua":

    filtered_df = filtered_df[
        filtered_df["Status"] == selected_status
    ]


st.divider()


# ==================================================
# 7. STATISTIK TIKET
# ==================================================

st.subheader("Ticket Statistics")

total_ticket = len(filtered_df)

completed = len(
    filtered_df[filtered_df["Status"] == "Completed"]
)

pending = len(
    filtered_df[filtered_df["Status"] == "Pending"]
)

process = len(
    filtered_df[filtered_df["Status"] == "Process"]
)


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Tickets", total_ticket)

with col2:
    st.metric("Completed", completed)

with col3:
    st.metric("Pending", pending)

with col4:
    st.metric("In Process", process)


st.divider()


# ==================================================
# 8. GRAFIK ANALISIS
# ==================================================

st.subheader("Ticket Analysis")

chart1, chart2 = st.columns(2)


# GRAFIK PERANGKAT

with chart1:

    st.markdown("**Tickets by Device**")

    if not filtered_df.empty:

        device_data = filtered_df["Perangkat"].value_counts()

        fig1, ax1 = plt.subplots(figsize=(7, 4))

        fig1.patch.set_facecolor("#FFFFFF")
        ax1.set_facecolor("#FFFFFF")

        device_data.plot(
            kind="bar",
            ax=ax1,
            color="#3478C8",
            edgecolor="white"
        )

        ax1.set_xlabel("Perangkat", color="#34465A")
        ax1.set_ylabel("Jumlah Tiket", color="#34465A")
        ax1.tick_params(axis="x", rotation=0, colors="#34465A")
        ax1.tick_params(axis="y", colors="#34465A")

        ax1.spines["top"].set_visible(False)
        ax1.spines["right"].set_visible(False)

        plt.tight_layout()

        st.pyplot(fig1)
        plt.close(fig1)

    else:

        st.info("Tidak ada data untuk ditampilkan.")


# GRAFIK STATUS

with chart2:

    st.markdown("**Tickets by Status**")

    if not filtered_df.empty:

        status_data = filtered_df["Status"].value_counts()

        fig2, ax2 = plt.subplots(figsize=(7, 4))

        fig2.patch.set_facecolor("#FFFFFF")

        ax2.pie(
            status_data,
            labels=status_data.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=["#3478C8", "#F0AD4E", "#36A69A"],
            textprops={"color": "#26374A"}
        )

        ax2.axis("equal")

        plt.tight_layout()

        st.pyplot(fig2)
        plt.close(fig2)

    else:

        st.info("Tidak ada data untuk ditampilkan.")


st.divider()


# ==================================================
# 9. TABEL LAPORAN
# ==================================================

st.subheader("Ticket Reports")

st.caption(
    f"Menampilkan {len(filtered_df)} dari {len(df)} laporan."
)

if not filtered_df.empty:

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True,
        height=400
    )

else:

    st.info("Tidak ada laporan yang sesuai dengan filter.")



# ==================================================
# 10. DOWNLOAD CSV
# ==================================================

st.subheader("Download Report")

st.markdown(
    "Unduh data laporan tiket IT Support "
    "dalam format CSV yang kompatibel dengan Excel."
)

csv_data = filtered_df.to_csv(
    index=False,
    sep=";",
    encoding="utf-8-sig"
)

st.download_button(
    label="📥 Download Ticket Data (CSV)",
    data=csv_data,
    file_name="it_support_ticket_report.csv",
    mime="text/csv",
    key="download_ticket_report"
)

# ==================================================
# DOWNLOAD EXCEL
# ==================================================

from io import BytesIO
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

excel_buffer = BytesIO()

with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:

    filtered_df.to_excel(
        writer,
        index=False,
        sheet_name="Ticket Reports"
    )

    worksheet = writer.sheets["Ticket Reports"]

    # FORMAT HEADER
    for cell in worksheet[1]:
        cell.fill = PatternFill(
            start_color="17365D",
            end_color="17365D",
            fill_type="solid"
        )

        cell.font = Font(
            color="FFFFFF",
            bold=True
        )

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

    # FORMAT DATA
    for row in worksheet.iter_rows(min_row=2):
        for cell in row:
            cell.font = Font(color="000000")
            cell.alignment = Alignment(vertical="center")

            cell.border = Border(
                bottom=Side(
                    style="thin",
                    color="DCE4EF"
                )
            )

    # LEBAR KOLOM OTOMATIS
    for column in worksheet.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)

        for cell in column:
            if cell.value is not None:
                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        worksheet.column_dimensions[column_letter].width = min(
            max_length + 4,
            40
        )

    # FILTER OTOMATIS
    worksheet.freeze_panes = "A2"
    worksheet.auto_filter.ref = worksheet.dimensions

    worksheet.row_dimensions[1].height = 25

st.download_button(
    label="📊 Download Excel (.xlsx)",
    data=excel_buffer.getvalue(),
    file_name="it_support_ticket_report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    key="download_ticket_excel"
)


# ==================================================
# 11. FOOTER
# ==================================================

st.divider()

st.caption(
    "IT Support Ticket Analysis Dashboard | "
    "Python • Pandas • Matplotlib • Streamlit"
)
