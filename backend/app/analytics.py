import geopandas as gpd
from shapely.geometry import Polygon
import numpy as np

def simulate_ndvi(coords):
    """
    Simulates NDVI data for a given polygon.
    In a real scenario, this would fetch satellite data from Sentinel-2 or Landsat.
    """
    # Create a polygon from coordinates
    poly = Polygon(coords)
    area = poly.area * 10**6  # Rough area calculation
    
    # Generate mock NDVI values (normalized difference vegetation index)
    # Range is -1 to 1; for crops, 0.4 to 0.9 is typical health.
    avg_ndvi = np.random.uniform(0.6, 0.85)
    
    # Simulation logic for yield: (Yield = Area * NDVI * Factor)
    yield_factor = 5.2 # tons per hectare
    est_yield = (area * avg_ndvi * yield_factor) / 1000
    
    return {
        "health_index": round(avg_ndvi, 2),
        "estimated_yield": f"{round(est_yield, 2)} tons",
        "soil_moisture": f"{np.random.randint(40, 75)}%",
        "pest_risk": "Low" if avg_ndvi > 0.7 else "Moderate",
        "area_sq_m": round(area, 2)
    }
