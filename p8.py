import cv2 as cv
import numpy as np

# lists of zones using curly brackets so there are no duplicates
planned_zones   = {"Z1", "Z2", "Z3", "Z5", "Z7"} 
restricted_zones = {"Z3", "Z5", "Z6", "Z8"} 
cleared_zones   = {"Z1", "Z2", "Z3", "Z4", "Z5", "Z6", "Z7", "Z8"}

# finding zones that are in both planned and restricted lists
intersecting_zones = planned_zones.intersection(restricted_zones)
print(f"Planned zones that are restricted: {intersecting_zones}")

# taking away the restricted zones from our planned zones to be safe
safe_zones = planned_zones.difference(intersecting_zones)
print(f"Safe zones: {safe_zones}")

# finding zones that are only in one list but not in both
non_overlapping = planned_zones.symmetric_difference(intersecting_zones)
print(f"Symmetric difference zones: {non_overlapping}")

# checking if all planned zones are inside the cleared zones list
if planned_zones.issubset(cleared_zones):
    print("All planned zones are fully cleared.")
else:
    print("Warning: Some planned zones are subset of cleared zones.")

# adding a new zone called Z9 to our planned list
planned_zones.add("Z9")

# throwing away zone Z7 from our planned list
planned_zones.discard("Z7")

# smashing all the zone lists together to get one big list of unique zones
all_unique_zones = planned_zones.union(intersecting_zones, cleared_zones)
print(f"Total unique zones count across all sets: {len(all_unique_zones)}")