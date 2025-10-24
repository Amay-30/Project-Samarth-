class QueryPlanner:
    @staticmethod
    def plan_query(entities):
        query_plan = {
            "agri_data": {
                "filters": {
                    "state": entities["states"] if entities["states"] else None,
                    "crop": entities["crops"] if entities["crops"] else None,
                    "year": entities["years"] if entities["years"] else None
                }
            },
            "climate_data": {
                "filters": {
                    "state": entities["states"] if entities["states"] else None,
                    "year": entities["years"] if entities["years"] else None
                }
            }
        }
        print(f"Query plan: {query_plan}")  # Debug line
        return query_plan
