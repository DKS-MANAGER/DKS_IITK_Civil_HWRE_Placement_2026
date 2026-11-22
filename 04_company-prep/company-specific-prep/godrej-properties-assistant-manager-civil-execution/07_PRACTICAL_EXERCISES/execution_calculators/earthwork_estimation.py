"""
Earthwork Volume & Foundation Excavation Estimator per IS 1200 Part 1
Practical Execution Calculator for Assistant Manager (Civil Execution)
"""

import math

class EarthworkEstimator:
    @classmethod
    def trapezoidal_volume(cls, cross_sectional_areas: list, interval_distance_m: float) -> float:
        """
        Average End Area Rule per IS 1200 Part 1:
        V = D * [ (A_0 + A_n)/2 + sum(A_1 ... A_{n-1}) ]
        """
        n = len(cross_sectional_areas)
        if n < 2:
            raise ValueError("Trapezoidal volume requires at least 2 cross sections.")
        
        sum_intermediates = sum(cross_sectional_areas[1:-1])
        end_average = (cross_sectional_areas[0] + cross_sectional_areas[-1]) / 2.0
        volume = interval_distance_m * (end_average + sum_intermediates)
        return round(volume, 2)

    @classmethod
    def prismoidal_volume(cls, cross_sectional_areas: list, interval_distance_m: float) -> float:
        """
        Prismoidal Formula (Simpson's Rule for Earthwork) per IS 1200 Part 1:
        Requires odd number of cross-sections (even number of intervals).
        V = (D / 3) * [ (A_0 + A_n) + 4 * sum(A_odd) + 2 * sum(A_even) ]
        """
        n = len(cross_sectional_areas)
        if n < 3 or n % 2 == 0:
            raise ValueError(f"Prismoidal rule requires an odd number of cross-sections (got {n}).")
        
        odd_sum = sum(cross_sectional_areas[i] for i in range(1, n - 1, 2))
        even_sum = sum(cross_sectional_areas[i] for i in range(2, n - 1, 2))
        end_sum = cross_sectional_areas[0] + cross_sectional_areas[-1]
        
        volume = (interval_distance_m / 3.0) * (end_sum + 4.0 * odd_sum + 2.0 * even_sum)
        return round(volume, 2)

    @classmethod
    def prismoidal_correction(cls, area_start: float, area_mid: float, area_end: float,
                              total_length_m: float) -> float:
        """
        Calculates prismoidal correction C_p = V_trap - V_prism.
        For uniform slope: C_p = (L / 6) * (A_0 + A_2 - 2*A_1).
        """
        c_p = (total_length_m / 6.0) * (area_start + area_end - 2.0 * area_mid)
        return round(c_p, 2)

    @classmethod
    def trench_excavation(cls, length_m: float, bottom_width_m: float, depth_m: float,
                          side_slope_h_to_v: float = 0.5, swell_factor: float = 1.15):
        """
        Calculates bank volume (in-situ solid cut) and loose hauling volume for a sloped trench/pit:
        Top width = bottom_width + 2 * (side_slope * depth)
        Area = depth * (bottom_width + side_slope * depth)
        """
        top_width = bottom_width_m + 2.0 * (side_slope_h_to_v * depth_m)
        cross_section_area = depth_m * (bottom_width_m + side_slope_h_to_v * depth_m)
        bank_volume_m3 = cross_section_area * length_m
        loose_haul_m3 = bank_volume_m3 * swell_factor
        
        return {
            "top_width_m": round(top_width, 2),
            "cross_section_area_sqm": round(cross_section_area, 2),
            "bank_volume_m3": round(bank_volume_m3, 2),
            "loose_volume_m3": round(loose_haul_m3, 2),
            "trips_10m3_tipper": math.ceil(loose_haul_m3 / 10.0)
        }
