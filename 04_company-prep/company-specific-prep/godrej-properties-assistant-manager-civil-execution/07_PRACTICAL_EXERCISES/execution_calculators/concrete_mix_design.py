"""
Concrete Mix Proportioning per IS 10262:2019 & IS 456:2000
Practical Execution Calculator for Assistant Manager (Civil Execution)
"""

import math

class ConcreteMixDesignIS10262:
    # Standard deviation table per IS 456 / IS 10262 Table 2 (when site records < 30 tests)
    ASSUMED_STD_DEV = {
        "M10": 3.5, "M15": 3.5,
        "M20": 4.0, "M25": 4.0,
        "M30": 5.0, "M35": 5.0, "M40": 5.0, "M45": 5.0, "M50": 5.0, "M55": 5.0, "M60": 5.0,
        "M65": 6.0, "M70": 6.0, "M75": 6.0, "M80": 6.0
    }

    # Factor X per IS 10262:2019 Table 2
    FACTOR_X = {
        "M10": 5.0, "M15": 5.0,
        "M20": 5.5, "M25": 5.5,
        "M30": 6.5, "M35": 6.5, "M40": 6.5, "M45": 6.5, "M50": 6.5, "M55": 6.5, "M60": 6.5,
        "M65": 8.0, "M70": 8.0, "M75": 8.0, "M80": 8.0
    }

    # IS 456:2000 Table 5: Minimum Cementitious Content & Maximum Free W/C for RCC
    EXPOSURE_RCC = {
        "mild": {"min_cement": 300, "max_wc": 0.55, "min_grade": "M20"},
        "moderate": {"min_cement": 300, "max_wc": 0.50, "min_grade": "M25"},
        "severe": {"min_cement": 320, "max_wc": 0.45, "min_grade": "M30"},
        "very_severe": {"min_cement": 340, "max_wc": 0.45, "min_grade": "M35"},
        "extreme": {"min_cement": 360, "max_wc": 0.40, "min_grade": "M40"}
    }

    # Standard water content per m3 for 50mm slump with angular aggregates (Table 4)
    WATER_CONTENT_50MM = {
        10: 208,
        20: 186,
        40: 165
    }

    @classmethod
    def target_mean_strength(cls, fck: float, std_dev: float = None) -> float:
        """
        Calculates target mean compressive strength f'm per IS 10262:2019 Clause 4.2:
        f'm = max(fck + 1.65 * s, fck + X)
        """
        grade_key = f"M{int(round(fck))}"
        if std_dev is None:
            s = cls.ASSUMED_STD_DEV.get(grade_key, 5.0)
        else:
            s = std_dev
        
        x_factor = cls.FACTOR_X.get(grade_key, 6.5)
        
        fm1 = fck + 1.65 * s
        fm2 = fck + x_factor
        return round(max(fm1, fm2), 2)

    @classmethod
    def get_exposure_limits(cls, exposure: str):
        key = exposure.lower().replace(" ", "_")
        if key not in cls.EXPOSURE_RCC:
            raise ValueError(f"Unknown exposure condition: '{exposure}'. Valid: {list(cls.EXPOSURE_RCC.keys())}")
        return cls.EXPOSURE_RCC[key]

    @classmethod
    def adjust_batch_water_for_moisture(cls, design_water: float, fine_agg_qty: float, fine_moisture_pct: float,
                                         coarse_agg_qty: float, coarse_absorption_pct: float,
                                         coarse_moisture_pct: float = 0.0):
        """
        Adjusts plant batch water for free surface moisture in sand and water absorption in coarse aggregate per IS 10262:2019 Clause 5.6:
        - Free water contribution from sand = fine_agg_qty * (fine_moisture_pct / 100.0)
        - Water absorbed by dry stone = coarse_agg_qty * (coarse_absorption_pct / 100.0)
        - Free water from wet stone = coarse_agg_qty * (coarse_moisture_pct / 100.0)
        - Net batch water = design_water - (free water contributed) + (water absorbed)
        - Batched fine aggregate mass = fine_agg_qty * (1.0 + fine_moisture_pct / 100.0)
        - Batched coarse aggregate mass = coarse_agg_qty * (1.0 + coarse_moisture_pct / 100.0)
        """
        fine_water = fine_agg_qty * (fine_moisture_pct / 100.0)
        coarse_water_absorbed = coarse_agg_qty * (coarse_absorption_pct / 100.0)
        coarse_water_surface = coarse_agg_qty * (coarse_moisture_pct / 100.0)
        
        net_contrib = (fine_water + coarse_water_surface) - coarse_water_absorbed
        net_water = design_water - net_contrib
        
        adjusted_fine = fine_agg_qty * (1.0 + fine_moisture_pct / 100.0)
        adjusted_coarse = coarse_agg_qty * (1.0 + coarse_moisture_pct / 100.0)
        
        return {
            "net_batch_water": round(net_water, 2),
            "adjusted_fine_agg": round(adjusted_fine, 2),
            "adjusted_coarse_agg": round(adjusted_coarse, 2),
            "water_from_sand": round(fine_water, 2),
            "water_absorbed_by_stone": round(coarse_water_absorbed, 2),
            "water_from_stone_surface": round(coarse_water_surface, 2)
        }

    @classmethod
    def proportion_mix(cls, fck: float, exposure: str, max_agg_size: int = 20,
                       target_slump: int = 150, superplasticizer_reduction: float = 0.20,
                       sp_gravity_cement: float = 3.15, sp_gravity_coarse: float = 2.74,
                       sp_gravity_fine: float = 2.65, coarse_ratio_zone2: float = 0.62):
        """
        Full absolute volume mix design per IS 10262:2019.
        """
        limits = cls.get_exposure_limits(exposure)
        target_fm = cls.target_mean_strength(fck)
        
        # Free water-cement ratio
        wc_ratio = limits["max_wc"]
        
        # Base water content for 50mm slump
        base_water = cls.WATER_CONTENT_50MM.get(max_agg_size, 186)
        
        # Slump adjustment: add 3% for every 25mm over 50mm
        extra_slump = max(0, target_slump - 50)
        slump_factor = 1.0 + (extra_slump / 25.0) * 0.03
        water_with_slump = base_water * slump_factor
        
        # Superplasticizer water reduction
        design_water = water_with_slump * (1.0 - superplasticizer_reduction)
        
        # Cementitious content
        cement_content = design_water / wc_ratio
        cement_content = max(cement_content, limits["min_cement"])
        if cement_content > 450.0:
            cement_content = 450.0 # IS 456 max cap without special approval
        
        # Absolute volume method
        # Vol = Mass / (Sp.Gr * 1000)
        vol_water = design_water / (1.0 * 1000.0)
        vol_cement = cement_content / (sp_gravity_cement * 1000.0)
        vol_air = 0.01 # 1.0% entrapped air for 20mm aggregate per IS 10262 Table 3
        
        vol_aggregates = 1.0 - (vol_water + vol_cement + vol_air)
        
        # Split between coarse and fine aggregate
        vol_coarse = vol_aggregates * coarse_ratio_zone2
        vol_fine = vol_aggregates * (1.0 - coarse_ratio_zone2)
        
        mass_coarse = vol_coarse * sp_gravity_coarse * 1000.0
        mass_fine = vol_fine * sp_gravity_fine * 1000.0
        
        return {
            "target_mean_strength": target_fm,
            "wc_ratio": round(wc_ratio, 2),
            "cement_content_kg": round(cement_content, 1),
            "design_water_liters": round(design_water, 1),
            "coarse_agg_kg": round(mass_coarse, 1),
            "fine_agg_kg": round(mass_fine, 1),
            "density_kg_per_m3": round(cement_content + design_water + mass_coarse + mass_fine, 1)
        }
