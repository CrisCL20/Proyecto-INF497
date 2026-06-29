import unicodedata
import pandas as pd
import geopandas as gpd

def normalizar(texto):
    """Quita tildes y convierte a mayúsculas para hacer match."""
    if pd.isna(texto):
        return texto
    texto = str(texto).strip().upper()
    texto = unicodedata.normalize('NFD', texto)
    texto = ''.join(c for c in texto if unicodedata.category(c) != 'Mn')
    return texto

def process_zone_data(zonas_path, micro_areas, micro_geo):
    
    gdf_zona = gpd.read_file(zonas_path)
    df_areas = pd.read_csv(micro_areas, sep=";")
    df_geo = pd.read_csv(micro_geo, sep=";")
    df_geo = df_geo[["REGION", "PROVINCIA", "COMUNA", "AREA"]]
    
    ### --- Filtrar provincias
    gdf_zona = gdf_zona.loc[lambda x: ~x.NOM_PROVIN.isin(['ISLA DE PASCUA'])]
    gdf_zona.to_crs(epsg=32719, inplace=True)
    
    ### --- castear a enteros columnas de identificadores
    cols_int = ["REGION", "PROVINCIA", "COMUNA", "DISTRITO"]
    for col in cols_int:
        gdf_zona[col] = gdf_zona[col].astype(int)

    ### --- Filtrar por zonas urbanas
    gdf_zona = gdf_zona.merge(df_geo).merge(df_areas)
    gdf_zona = gdf_zona.loc[lambda x: x.AREA == 1].drop_duplicates()
    

    ### --- Normalizar comunas
    gdf_zona.loc[:, "NOM_COMUNA"] = gdf_zona.NOM_COMUNA.apply(normalizar)

    return gdf_zona

def fmt(test):
    stat, p = test
    return f"stat = {stat:8.2f}   p = {p:.2e}"

def print_spatial_tests(model):
    print("Tests LM espaciales (sobre residuos de OLS):")
    print(f"  LM-error          {fmt(model.lm_error)}")
    print(f"  LM-lag            {fmt(model.lm_lag)}")
    print(f"  Robust LM-error   {fmt(model.rlm_error)}")
    print(f"  Robust LM-lag     {fmt(model.rlm_lag)}")