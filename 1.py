from pyproj import Transformer, Geod

t = Transformer.from_crs('EPSG:4326','EPSG:3857',always_xy=True)
x,y = t.transform(118.10,24.48)
print(x,y)

t2 = Transformer.from_crs('EPSG:4326','EPSG:4548',always_xy=True)
x,y = t.transform(118.10,24.48)
print(x,y)

g = Geod(ellps='WGS84')
print(g.inv(118.10,24.48,118.20,24.48)[2])