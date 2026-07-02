import pandas as pd
import numpy as np

from pathlib import Path

# Crea la cartella "input" se non esiste
Path("input").mkdir(exist_ok=True)

# PARTE 1 - CREAZIONE DAFRAME 

# DataFrame clienti.csv

clienti_tot = 5_000

clienti = pd.DataFrame({
    "id_cliente": np.arange(1, clienti_tot + 1),
    "nome_cliente": ["Cliente_N_"+str(i) for i in range(1, clienti_tot + 1)],
    "regione": np.random.choice(["Abruzzo", "Molise", "Puglia", "Campania", "Lazio", "Calabria", "Sicilia", "Sardegna", "Lombardia", "Piemonte"], size=clienti_tot),
    "segmento": np.random.choice(["Gold", "Silver", "Bronze"], size=clienti_tot)
})

clienti.to_csv("input/clienti.csv", index=False)

# DataFrame prodotti.json

prodotti_tot = 20

prodotti = pd.DataFrame({
    "id_prodotto": np.arange(1, prodotti_tot + 1),
    "nome_prodotto": ["Prodotto_N_"+str(i) for i in range(1, prodotti_tot + 1)],
    "prezzo_unitario": np.round(np.random.uniform(5,50, size=prodotti_tot), 2),
    "categoria": np.random.choice(["Libri", "Elettronica", "Abbigliamento", "Casa"], size=prodotti_tot),
    "fornitore": np.random.choice(["Fornitore X", "Fornitore Y", "Fornitore Z", "Fornitore W", "Fornitore K"], size=prodotti_tot)
})

prodotti.to_json("input/prodotti.json")

# DataFrame ordini.csv

ordini_tot = 100_000

ordini = pd.DataFrame({
    "id_ordine": np.arange(1, ordini_tot + 1),
    "id_cliente": np.random.randint(1, clienti_tot + 1, size=ordini_tot),
    "id_prodotto": np.random.randint(1, prodotti_tot + 1, size=ordini_tot),
    "quantità": np.random.randint(1,5, size=ordini_tot),
    "data_ordine": pd.to_datetime("2025-01-01") + pd.to_timedelta(np.random.randint(0, 365, size=ordini_tot), unit="D"),
})

ordini.to_csv("input/ordini.csv", index=False)

# PARTE 2 - CREARE DATAFRAME UNIFICATO

# Lettura file
df_clienti = pd.read_csv("input/clienti.csv")
df_prodotti = pd.read_json("input/prodotti.json")
df_ordini = pd.read_csv("input/ordini.csv")

# merge (left)
df_unificato = df_ordini.merge(df_prodotti, on="id_prodotto", how="left").merge(df_clienti, on="id_cliente", how="left")

print(df_unificato.head())

# PARTE 3 - OTTIMIZZAZIONE

# Calcolo memoria utilizzata prima dell'ottimizzazione
mem_before = df_unificato.memory_usage(deep=True).sum() / 1024**2
print(f"Memoria prima: {mem_before:.2f} MB")

# Ottimizzazione tipi
df_unificato["regione"] = df_unificato["regione"].astype("category")
df_unificato["segmento"] = df_unificato["segmento"].astype("category")
df_unificato["categoria"] = df_unificato["categoria"].astype("category")
df_unificato["fornitore"] = df_unificato["fornitore"].astype("category")
df_unificato["quantità"] = df_unificato["quantità"].astype("int16")
df_unificato["prezzo_unitario"] = df_unificato["prezzo_unitario"].astype("float32")
df_unificato["data_ordine"] = pd.to_datetime(df_unificato["data_ordine"])

# Calcolo memoria utilizzata dopo dell'ottimizzazione
mem_after = df_unificato.memory_usage(deep=True).sum() / 1024**2
print(f"Memoria dopo: {mem_after:.2f} MB")

# Stampo anche la memoria risparmiata
print(f"Memoria risparmiata: {mem_before - mem_after:.2f} MB")

# PARTE 4 - CREARE COLONNE E FILTRARE I DATI

# Creo la nuova colona
df_unificato["ValoreTotale"] = df_unificato["prezzo_unitario"] * df_unificato["quantità"]

print(df_unificato.head(10))

# Filtro i dati

# Ordini con ValoreTotale > 100 per clienti di Tipo Bronze
bronze_100 = df_unificato.query("segmento=='Bronze' and ValoreTotale>100").copy()

print(bronze_100.info())
print(bronze_100.head())

# Ordini con ValoreTotale > 100 per clienti di Tipo Silver
silver_100 = df_unificato.query("segmento=='Silver' and ValoreTotale>100").copy()

print(silver_100.info())
print(silver_100.head())

# Ordini con ValoreTotale > 100 per clienti di Tipo Gold
gold_100 = df_unificato.query("segmento=='Gold' and ValoreTotale>100").copy()

print(gold_100.info())
print(gold_100.head())