"""
Unit & Dynamic Validation Test Suite for Practical Civil Execution Calculators
Tests variable inputs, edge cases, statutory boundaries, and mathematical rigor.
"""

import unittest
import math
from concrete_mix_design import ConcreteMixDesignIS10262
from bar_bending_schedule import BarBendingSchedule
from earthwork_estimation import EarthworkEstimator
from contractor_ra_billing import ContractorRABilling

class TestConcreteMixDesign(unittest.TestCase):
    def test_target_mean_strength_variable_grades(self):
        # M35 with known sigma = 5.0 -> f'm = 35 + 1.65(5.0) = 43.25
        fm_m35 = ConcreteMixDesignIS10262.target_mean_strength(35.0, 5.0)
        self.assertEqual(fm_m35, 43.25)

        # M25 with default sigma = 4.0 -> f'm = max(25 + 1.65*4.0, 25 + 5.5) = max(31.6, 30.5) = 31.6
        fm_m25 = ConcreteMixDesignIS10262.target_mean_strength(25.0)
        self.assertEqual(fm_m25, 31.6)

        # M40 with custom sigma = 4.5 -> f'm = max(40 + 1.65*4.5, 40 + 6.5) = max(47.425, 46.5)
        fm_m40 = ConcreteMixDesignIS10262.target_mean_strength(40.0, 4.5)
        self.assertAlmostEqual(fm_m40, 47.425, delta=0.01)

    def test_exposure_conditions_limits(self):
        severe = ConcreteMixDesignIS10262.get_exposure_limits("severe")
        self.assertEqual(severe["min_cement"], 320)
        self.assertEqual(severe["max_wc"], 0.45)

        extreme = ConcreteMixDesignIS10262.get_exposure_limits("extreme")
        self.assertEqual(extreme["min_cement"], 360)
        self.assertEqual(extreme["max_wc"], 0.40)

        with self.assertRaises(ValueError):
            ConcreteMixDesignIS10262.get_exposure_limits("invalid_exposure")

    def test_moisture_adjustment_variable_weather(self):
        # Design water: 152 L, sand moisture: 3%, stone dry with absorption: 1%
        res = ConcreteMixDesignIS10262.adjust_batch_water_for_moisture(
            design_water=152.0,
            fine_agg_qty=700.0,
            fine_moisture_pct=3.0,
            coarse_agg_qty=1150.0,
            coarse_absorption_pct=1.0
        )
        self.assertEqual(res["net_batch_water"], 142.5)
        self.assertEqual(res["water_from_sand"], 21.0)
        self.assertEqual(res["water_absorbed_by_stone"], 11.5)
        self.assertEqual(res["adjusted_fine_agg"], 721.0)
        self.assertEqual(res["adjusted_coarse_agg"], 1150.0) # Dry stone batch weight is unreduced

        # Scenario 2: Monsoon with coarse aggregate also having 1.5% surface moisture
        res2 = ConcreteMixDesignIS10262.adjust_batch_water_for_moisture(
            design_water=152.0,
            fine_agg_qty=700.0,
            fine_moisture_pct=4.0, # 28.0 L
            coarse_agg_qty=1150.0,
            coarse_absorption_pct=1.0, # 11.5 L absorbed
            coarse_moisture_pct=1.5 # 17.25 L surface water
        )
        # Net contrib = (28.0 + 17.25) - 11.5 = 33.75 L
        # Net water = 152.0 - 33.75 = 118.25 L
        self.assertEqual(res2["net_batch_water"], 118.25)
        self.assertEqual(res2["adjusted_fine_agg"], 728.0)
        self.assertEqual(res2["adjusted_coarse_agg"], 1167.25)

    def test_full_mix_proportioning_density_sanity(self):
        mix = ConcreteMixDesignIS10262.proportion_mix(35.0, "severe")
        # Fresh concrete density should be between 2300 and 2550 kg/m3
        self.assertGreater(mix["density_kg_per_m3"], 2300.0)
        self.assertLess(mix["density_kg_per_m3"], 2550.0)
        self.assertGreaterEqual(mix["cement_content_kg"], 320.0)
        self.assertLessEqual(mix["cement_content_kg"], 450.0)


class TestBarBendingSchedule(unittest.TestCase):
    def test_rebar_unit_weights(self):
        # 16mm rebar: 16^2 / 162.1966 = 1.5783 kg/m
        w16 = BarBendingSchedule.unit_weight(16.0)
        self.assertAlmostEqual(w16, 1.5783, places=3)

        # 20mm rebar: 20^2 / 162.1966 = 2.4661 kg/m
        w20 = BarBendingSchedule.unit_weight(20.0)
        self.assertAlmostEqual(w20, 2.4661, places=3)

        # 8mm tie: 8^2 / 162.1966 = 0.3946 kg/m
        w8 = BarBendingSchedule.unit_weight(8.0)
        self.assertAlmostEqual(w8, 0.3946, places=3)

    def test_bend_deductions_per_is2502(self):
        dia = 20.0
        self.assertEqual(BarBendingSchedule.bend_deduction(dia, 45), 20.0)
        self.assertEqual(BarBendingSchedule.bend_deduction(dia, 90), 40.0)
        self.assertEqual(BarBendingSchedule.bend_deduction(dia, 135), 60.0)
        self.assertEqual(BarBendingSchedule.bend_deduction(dia, 180), 80.0)

    def test_beam_bottom_bar_cutting_length(self):
        # Clear span: 5000mm, bearings: 300mm each, cover: 25mm, dia: 20mm
        # Gross = 5600, Straight = 5550, Hooks = 2*240 = 480, Bends deduct = 2*40 = 80
        # Cut = 5550 + 480 - 80 = 5950 mm
        cut_len = BarBendingSchedule.beam_bottom_bar_cutting_length(
            clear_span_mm=5000.0,
            left_bearing_mm=300.0,
            right_bearing_mm=300.0,
            clear_cover_mm=25.0,
            diameter_mm=20.0
        )
        self.assertEqual(cut_len, 5950.0)

    def test_tonnage_and_wastage_aggregation(self):
        items = [
            {"dia": 20.0, "length_m": 5.95, "count": 100}, # 595m * 2.4661 = 1467.33 kg
            {"dia": 16.0, "length_m": 12.0, "count": 50}    # 600m * 1.5783 = 946.98 kg
        ]
        res = BarBendingSchedule.calculate_tonnage_and_wastage(items, scrap_allowance_pct=2.5)
        expected_net_mt = (1467.33 + 946.98) / 1000.0
        self.assertAlmostEqual(res["net_tonnage_MT"], expected_net_mt, delta=0.01)
        self.assertAlmostEqual(res["scrap_tonnage_MT"], res["net_tonnage_MT"] * 0.025, delta=0.005)


class TestEarthworkEstimator(unittest.TestCase):
    def test_trapezoidal_volume(self):
        # Areas at 20m interval: 100 sqm, 150 sqm, 200 sqm
        # V = 20 * [(100 + 200)/2 + 150] = 20 * [150 + 150] = 6000 m3
        v = EarthworkEstimator.trapezoidal_volume([100.0, 150.0, 200.0], 20.0)
        self.assertEqual(v, 6000.0)

    def test_prismoidal_volume(self):
        # Simpson's rule: V = (20/3) * [(100 + 200) + 4*(150) + 0] = (20/3) * [300 + 600] = 6000 m3
        v = EarthworkEstimator.prismoidal_volume([100.0, 150.0, 200.0], 20.0)
        self.assertEqual(v, 6000.0)

    def test_trench_sloped_excavation(self):
        res = EarthworkEstimator.trench_excavation(
            length_m=100.0,
            bottom_width_m=2.0,
            depth_m=3.0,
            side_slope_h_to_v=0.5,
            swell_factor=1.15
        )
        # Top width = 2.0 + 2*(0.5*3.0) = 5.0m
        # Area = 3.0 * (2.0 + 1.5) = 10.5 sqm
        # Bank vol = 10.5 * 100 = 1050 m3
        # Loose vol = 1050 * 1.15 = 1207.5 m3
        self.assertEqual(res["top_width_m"], 5.0)
        self.assertEqual(res["cross_section_area_sqm"], 10.5)
        self.assertEqual(res["bank_volume_m3"], 1050.0)
        self.assertEqual(res["loose_volume_m3"], 1207.5)
        self.assertEqual(res["trips_10m3_tipper"], 121)


class TestContractorRABilling(unittest.TestCase):
    def test_standard_corporate_ra_bill(self):
        # Gross = Rs. 40,00,000, Corporate contractor, Retention 5%, Advance 10%
        bill = ContractorRABilling.process_ra_bill(
            gross_certified_work=4000000.0,
            retention_pct=5.0,
            mob_advance_recovery_pct=10.0,
            is_corporate_contractor=True,
            contract_value=10000000.0
        )
        # Contract recoveries: 5% (200,000) + 10% (400,000) = 600,000 -> Subtotal = 3,400,000
        # Statutory: TDS 2% (80,000), GST TDS 2% (80,000), BOCW 1% (40,000) = 200,000
        # Net = 3,400,000 - 200,000 = 3,200,000
        self.assertEqual(bill["contractual_recoveries"]["retention_amount"], 200000.0)
        self.assertEqual(bill["contractual_recoveries"]["mob_advance_recovery_amount"], 400000.0)
        self.assertEqual(bill["statutory_withholdings"]["tds_194c_amount"], 80000.0)
        self.assertEqual(bill["statutory_withholdings"]["gst_tds_51_amount"], 80000.0)
        self.assertEqual(bill["statutory_withholdings"]["bocw_cess_amount"], 40000.0)
        self.assertEqual(bill["net_amount_payable"], 3200000.0)

    def test_individual_contractor_reduced_tds(self):
        # Individual contractor gets 1% TDS u/s 194C
        bill = ContractorRABilling.process_ra_bill(
            gross_certified_work=1000000.0,
            retention_pct=5.0,
            mob_advance_recovery_pct=0.0,
            is_corporate_contractor=False,
            contract_value=2000000.0
        )
        self.assertEqual(bill["statutory_withholdings"]["tds_194c_rate_pct"], 1.0)
        self.assertEqual(bill["statutory_withholdings"]["tds_194c_amount"], 10000.0)

    def test_low_value_contract_no_gst_tds(self):
        # Contract value <= Rs. 2,50,000 has ZERO GST TDS u/s 51
        bill = ContractorRABilling.process_ra_bill(
            gross_certified_work=100000.0,
            retention_pct=5.0,
            mob_advance_recovery_pct=0.0,
            is_corporate_contractor=True,
            contract_value=200000.0
        )
        self.assertEqual(bill["statutory_withholdings"]["gst_tds_51_rate_pct"], 0.0)
        self.assertEqual(bill["statutory_withholdings"]["gst_tds_51_amount"], 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
