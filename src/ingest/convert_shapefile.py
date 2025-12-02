import geopandas as gpd
infile = "data/raw/neighborhoods/city_neighborhoods.shp"
outfile = "data/processed/neighborhoods.geojson"
nb = gpd.read_file(infile)
nb = nb.to_crs(epsg=4326)
nb.to_file(outfile, driver="GeoJSON")
print("Saved", outfile)
