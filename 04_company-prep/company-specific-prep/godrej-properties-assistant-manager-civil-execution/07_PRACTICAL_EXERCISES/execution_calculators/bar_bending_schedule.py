"""
Bar Bending Schedule (BBS) & Rebar Cutting Engine per IS 2502 & SP 34
Practical Execution Calculator for Assistant Manager (Civil Execution)
"""

import math

class BarBendingSchedule:
    # Standard densities
    STEEL_DENSITY_KG_M3 = 7850.0

    @classmethod
    def unit_weight(cls, diameter_mm: float) -> float:
        """
        Derives theoretical rebar weight per meter (kg/m) = d^2 / 162.2
        Exact formula: (pi/4) * (d/1000)^2 * 1 * 7850
        """
        return round(diameter_mm**2 / 162.1966, 4)

    @classmethod
    def bend_deduction(cls, diameter_mm: float, angle_degrees: int) -> float:
        """
        Deduction for rebar elongation during cold bending per IS 2502 Clause 4.2 / SP 34:
        - 45 deg bend: 1d
        - 90 deg bend: 2d
        - 135 deg bend: 3d
        - 180 deg hook: 4d
        """
        if angle_degrees == 45:
            return 1.0 * diameter_mm
        elif angle_degrees == 90:
            return 2.0 * diameter_mm
        elif angle_degrees == 135:
            return 3.0 * diameter_mm
        elif angle_degrees == 180:
            return 4.0 * diameter_mm
        else:
            # Pro-rata approximation
            return (angle_degrees / 45.0) * 1.0 * diameter_mm

    @classmethod
    def standard_hook_length(cls, diameter_mm: float, hook_type: str = "90_standard") -> float:
        """
        Hook addition per IS 2502 / IS 13920:
        - 90_standard: 12d extension past bend
        - 135_seismic: max(10d, 75mm) past bend per IS 13920 Clause 6.2.2
        - 180_u_hook: 16d total addition
        """
        if hook_type == "90_standard":
            return 12.0 * diameter_mm
        elif hook_type == "135_seismic":
            return max(10.0 * diameter_mm, 75.0)
        elif hook_type == "180_u_hook":
            return 16.0 * diameter_mm
        else:
            raise ValueError(f"Unknown hook type: {hook_type}")

    @classmethod
    def beam_bottom_bar_cutting_length(cls, clear_span_mm: float, left_bearing_mm: float,
                                       right_bearing_mm: float, clear_cover_mm: float,
                                       diameter_mm: float, hooks: int = 2) -> float:
        """
        Calculates cutting length of straight beam tensile bar anchored with 90° hooks at both ends.
        """
        gross_length = clear_span_mm + left_bearing_mm + right_bearing_mm
        straight_length = gross_length - 2.0 * clear_cover_mm
        hook_length = hooks * cls.standard_hook_length(diameter_mm, "90_standard")
        deduction = hooks * cls.bend_deduction(diameter_mm, 90)
        
        cutting_length = straight_length + hook_length - deduction
        return round(cutting_length, 2)

    @classmethod
    def column_stirrup_cutting_length(cls, col_width_mm: float, col_depth_mm: float,
                                      clear_cover_mm: float, tie_dia_mm: float) -> float:
        """
        Calculates rectangular column tie cutting length with two 135° seismic hooks.
        Perimeter of ties: 2*(a + b) + 2*hook - 5*bends (3 interior 90° bends + 2 corner 135° bends)
        """
        core_width = col_width_mm - 2.0 * clear_cover_mm
        core_depth = col_depth_mm - 2.0 * clear_cover_mm
        
        perimeter = 2.0 * (core_width + core_depth)
        two_hooks = 2.0 * cls.standard_hook_length(tie_dia_mm, "135_seismic")
        
        # 3 standard 90 deg corner bends (2d each) + 2 seismic 135 deg corner bends (3d each)
        bends_deduction = (3 * cls.bend_deduction(tie_dia_mm, 90)) + (2 * cls.bend_deduction(tie_dia_mm, 135))
        
        cutting_length = perimeter + two_hooks - bends_deduction
        return round(cutting_length, 2)

    @classmethod
    def calculate_tonnage_and_wastage(cls, bar_items: list, scrap_allowance_pct: float = 2.5):
        """
        Takes list of {'dia': mm, 'length_m': m, 'count': n} items,
        returns total net weight (MT), scrap weight (MT), and procurement total (MT).
        """
        net_kg = 0.0
        dia_breakdown = {}
        
        for item in bar_items:
            dia = item["dia"]
            total_m = item["length_m"] * item["count"]
            uw = cls.unit_weight(dia)
            weight = total_m * uw
            net_kg += weight
            dia_breakdown[dia] = round(dia_breakdown.get(dia, 0.0) + weight / 1000.0, 3)
        
        net_tonnage = net_kg / 1000.0
        scrap_tonnage = net_tonnage * (scrap_allowance_pct / 100.0)
        gross_procure_tonnage = net_tonnage + scrap_tonnage
        
        return {
            "net_tonnage_MT": round(net_tonnage, 3),
            "scrap_tonnage_MT": round(scrap_tonnage, 3),
            "procurement_total_MT": round(gross_procure_tonnage, 3),
            "dia_breakdown_MT": dia_breakdown
        }
