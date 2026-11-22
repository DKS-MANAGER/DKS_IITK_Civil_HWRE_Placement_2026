"""
Contractor Running Account (RA) Billing & Statutory Deductions Engine
Practical Execution Calculator for Assistant Manager (Civil Execution)
Governing Statutes:
- Section 194C, Income Tax Act, 1961 (TDS on Contractor Payments)
- Section 51, CGST Act, 2017 (GST TDS on Taxable Contract Supply > Rs 2.5 Lakhs)
- Section 3, BOCW Welfare Cess Act, 1996 (1% Labour Welfare Cess)
- Contractual Agreement Conditions (Retention Money 5-10% & Advance Recovery 10-15%)
"""

class ContractorRABilling:
    @classmethod
    def process_ra_bill(cls, gross_certified_work: float,
                         retention_pct: float = 5.0,
                         mob_advance_recovery_pct: float = 10.0,
                         is_corporate_contractor: bool = True,
                         contract_value: float = 5000000.0,
                         bocw_cess_applicable: bool = True):
        """
        Processes a Contractor Running Account (RA) Bill with statutory withholdings
        and contractual recoveries. Deductions are contract-dependent and statutory.
        """
        # 1. Contractual Recoveries
        retention_money = gross_certified_work * (retention_pct / 100.0)
        mob_advance_recovery = gross_certified_work * (mob_advance_recovery_pct / 100.0)
        total_contract_recoveries = retention_money + mob_advance_recovery
        net_after_contract_recoveries = gross_certified_work - total_contract_recoveries
        
        # 2. Statutory Withholdings
        # TDS u/s 194C: 1% for Individual/HUF, 2% for Corporate/LLP/Firm
        tds_rate = 2.0 if is_corporate_contractor else 1.0
        tds_194c = gross_certified_work * (tds_rate / 100.0)
        
        # GST TDS u/s 51: 2% (1% CGST + 1% SGST or 2% IGST) if total contract value > Rs. 2,50,000
        if contract_value > 250000.0:
            gst_tds_rate = 2.0
            gst_tds_51 = gross_certified_work * (gst_tds_rate / 100.0)
        else:
            gst_tds_rate = 0.0
            gst_tds_51 = 0.0
            
        # BOCW Labour Cess: 1% under BOCW Welfare Cess Act 1996
        if bocw_cess_applicable:
            bocw_cess = gross_certified_work * 0.01
        else:
            bocw_cess = 0.0
            
        total_statutory_withholdings = tds_194c + gst_tds_51 + bocw_cess
        
        # 3. Final Certified Amount Disbursed
        net_amount_payable = net_after_contract_recoveries - total_statutory_withholdings
        
        return {
            "gross_certified_work": round(gross_certified_work, 2),
            "contractual_recoveries": {
                "retention_pct": retention_pct,
                "retention_amount": round(retention_money, 2),
                "mob_advance_recovery_pct": mob_advance_recovery_pct,
                "mob_advance_recovery_amount": round(mob_advance_recovery, 2),
                "total_contract_recoveries": round(total_contract_recoveries, 2)
            },
            "net_after_contract_recoveries": round(net_after_contract_recoveries, 2),
            "statutory_withholdings": {
                "tds_194c_rate_pct": tds_rate,
                "tds_194c_amount": round(tds_194c, 2),
                "gst_tds_51_rate_pct": gst_tds_rate,
                "gst_tds_51_amount": round(gst_tds_51, 2),
                "bocw_cess_pct": 1.0 if bocw_cess_applicable else 0.0,
                "bocw_cess_amount": round(bocw_cess, 2),
                "total_statutory_withholdings": round(total_statutory_withholdings, 2)
            },
            "net_amount_payable": round(net_amount_payable, 2),
            "annotation": "Deductions are contract-dependent and statutory, not universal constants."
        }
