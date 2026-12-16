from ..src import fetcher
from ..src import parser
import sys

sys.path.append("..")

thick_bar = "=================================================="
thin_bar = "--------------------------------------------------"

def main():
    print(f"Test starting...\n{thick_bar}")

    print("test_distance_calculation_meters:")
    if not test_distance_calculation_meters(True):
        print("test_distance_calculation_meters() failed!")
    print(thin_bar)

def test_distance_calculation_meters(debug: bool) -> bool:
    coord1 = [32.87835015700379,-117.23181432176773]       # UCSD Central Campus (Google Maps)
    coord2 = [32.716414831290756,-117.15417350506618]      # City College (Google Maps)
    result = abs(geo_math.calculate_distance_meters(coord1, coord2))
    difference = result - 19.41*(10**3)
    if(debug): print(f"|coord1-coord2|={result}m")
    if(debug): print(f"python-google={difference}m")

    if ((result-19.41*(10**3)) > 100): return False
    else: return True

if __name__=="__main__":
    main()