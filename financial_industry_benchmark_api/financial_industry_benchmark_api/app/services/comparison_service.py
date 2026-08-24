class ComparisonService:
    def compare_scores(self, company_score, industry_score=100.0):
        gap = round(industry_score - company_score, 2)
        if gap > 0:
            status = "behind_industry_standard"
        elif gap < 0:
            status = "above_industry_standard"
        else:
            status = "at_industry_standard"
        return {"company_score": company_score, "industry_score": industry_score,
                "gap_points": abs(gap), "signed_gap": gap, "status": status}
